"""Bind a synthetic role to a private socket, then restrict its filesystem access."""

import ctypes
import errno
import json
import os
from pathlib import Path
import select
import socket
import subprocess
import sys

from turn_gate import TurnGate, digest, encode

MESSAGE_LIMIT = 16384


def restrict():
    # Same deny-by-default libseccomp mechanism exercised in #168's dummy ZIP run.
    library = ctypes.CDLL("libseccomp.so.2")
    library.seccomp_init.argtypes = [ctypes.c_uint32]
    library.seccomp_init.restype = ctypes.c_void_p
    library.seccomp_syscall_resolve_name.argtypes = [ctypes.c_char_p]
    library.seccomp_rule_add.argtypes = [ctypes.c_void_p, ctypes.c_uint32, ctypes.c_int, ctypes.c_uint]
    library.seccomp_load.argtypes = [ctypes.c_void_p]
    library.seccomp_release.argtypes = [ctypes.c_void_p]
    context = library.seccomp_init(0x00050000 | errno.EPERM)
    if not context:
        raise RuntimeError("seccomp initialization failed")
    try:
        for name in (
            "read", "write", "close", "brk", "mmap", "munmap", "mremap", "mprotect",
            "futex", "clock_gettime", "rt_sigreturn", "exit", "exit_group",
        ):
            syscall = library.seccomp_syscall_resolve_name(name.encode())
            if syscall < 0 or library.seccomp_rule_add(context, 0x7FFF0000, syscall, 0):
                raise RuntimeError(f"seccomp rule failed: {name}")
        result = library.seccomp_load(context)
        if result:
            raise OSError(-result, "seccomp filter could not load")
    finally:
        library.seccomp_release(context)


def worker(fd, plan):
    digest(None)  # Initialize hashing before restricting the process.
    restrict()

    def ask(request):
        os.write(fd, encode(request))
        raw = os.read(fd, MESSAGE_LIMIT + 1)
        if not raw or len(raw) > MESSAGE_LIMIT:
            raise RuntimeError("receipt acknowledgment unavailable")
        return json.loads(raw)

    if "probe_store" in plan:
        try:
            os.close(os.open(plan["probe_store"], os.O_RDONLY))
            replies = [{"code": "os_opened"}]
        except OSError as error:
            replies = [{"code": "os_denied", "errno": error.errno}]
    elif "score" in plan:
        key = ask({"op": "read", "artifact": "key"})
        returns = ask({"op": "read", "artifact": "returns"})
        if key["code"] == returns["code"] == "read":
            answers = key["value"]["answers"]
            value = {
                "key_sha256": key["sha256"], "returns_sha256": returns["sha256"],
                "grades": {arm: {question: text == answers[question] for question, text in fields.items()}
                           for arm, fields in returns["value"].items()},
            }
            replies = [ask({**plan["score"], "value": value, "sha256": digest(value)})]
        else:
            replies = [key, returns]
    else:
        replies = [ask(request) for request in plan["requests"]]
    os.write(1, encode(replies) + b"\n")
    os._exit(0)


def broker(path, pin, actor, plan, crash):
    gate = TurnGate(path, pin)
    parent, child = socket.socketpair(socket.AF_UNIX, socket.SOCK_SEQPACKET)
    with parent, child:
        process = subprocess.Popen(
            [sys.executable, str(Path(__file__).resolve()), "worker", str(child.fileno()), encode(plan).decode()],
            env={"PATH": os.defpath, "LANG": "C"}, stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, pass_fds=(child.fileno(),),
        )
        child.close()

        def checkpoint(position):
            if crash == position:
                os._exit({"before_commit": 70, "after_commit": 71}[position])

        try:
            while True:
                if not select.select([parent], [], [], 8)[0]:
                    raise TimeoutError
                raw = os.read(parent.fileno(), MESSAGE_LIMIT + 1)
                if not raw:
                    break
                reply = ({"code": "invalid_request"} if len(raw) > MESSAGE_LIMIT
                         else gate.dispatch(actor, json.loads(raw), checkpoint=checkpoint))
                os.write(parent.fileno(), encode(reply))
            stdout, stderr = process.communicate(timeout=8)
        except (TimeoutError, subprocess.TimeoutExpired):
            process.kill()
            _, stderr = process.communicate()
            raise RuntimeError(f"role worker timeout: {stderr.decode()}") from None
        if process.returncode:
            raise RuntimeError(f"role worker failed ({process.returncode}): {stderr.decode()}")
        sys.stdout.buffer.write(stdout)


if __name__ == "__main__":
    if sys.argv[1] == "worker":
        worker(int(sys.argv[2]), json.loads(sys.argv[3]))
    else:
        _, _, path, pin, actor, crash = sys.argv
        broker(path, pin, actor, json.load(sys.stdin), crash)
