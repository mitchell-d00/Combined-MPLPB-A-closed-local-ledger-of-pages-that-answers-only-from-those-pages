"""Exercise both browser request transports against new source-bound wording."""
import asyncio
from contextlib import contextmanager
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from threading import Thread
from unittest.mock import patch

from playwright.sync_api import expect, sync_playwright
from exercise import fixtures
from browser import bridge
from tools.ledger_ui import App, ThreadingHTTPServer, handler

ROLE = "Who was the architect of Juniper Hall?"
PRICE = "How much for kids at Juniper Hall?"
HOURS = "At what hour does Juniper Hall open?"


@contextmanager
def server(app):
    with ThreadingHTTPServer(("127.0.0.1", 0), handler(app)) as host:
        thread = Thread(target=host.serve_forever, kwargs={"poll_interval": 0.02}, daemon=True)
        thread.start()
        try:
            yield f"http://127.0.0.1:{host.server_port}"
        finally:
            host.shutdown()
            thread.join()


async def bridge_smoke(app):
    with patch.object(bridge, "app", app), patch.object(bridge, "remote", side_effect=AssertionError("Unexpected remote call")) as remote:
        answer = await bridge.dispatch("/api/query", {"corpus": "custom", "question": ROLE})
        chat = await bridge.dispatch("/api/chat", {"corpus": "custom", "message": PRICE, "local_only": True})
        assert answer["reader"]["answer_contract"]["text"] == "Architect: Amira Cole."
        assert chat["response"]["reader"]["answer_contract"]["text"] == "Child ticket price: $4."
        assert not remote.called
        return {"ask": answer, "chat": chat}


def chromium_smoke(app):
    with server(app) as origin, sync_playwright() as p:
        browser = p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
        page = browser.new_page()
        page.add_init_script("localStorage.setItem('mplpb-guide-choice', 'skipped')")
        page.route("**/*", lambda request: request.continue_() if request.request.url.startswith(origin + "/") else request.abort())
        page.goto(origin, wait_until="domcontentloaded")
        page.locator("#corpus option[value=custom]").wait_for(state="attached")
        page.locator("#corpus").select_option("custom")
        page.locator('button[data-view="chat"]').click()
        page.locator("#chat-mode-serious").click()
        expect(page.locator("#chat-mode")).to_contain_text("Serious mode · 1 MPLPB loaded")
        page.locator("#chat-input").fill(HOURS)
        with page.expect_response(lambda response: response.url.endswith("/api/chat")) as received:
            page.locator("#chat-send").click()
        data = received.value.json()
        assert data["response"]["reader"]["answer_contract"]["text"] == "Opening time: 08:05."
        expect(page.locator("#chat-messages")).to_contain_text("Opening time: 08:05.")
        via_api = page.evaluate("""async ({role, price}) => ({
            ask: await window.MPLPB.query(role, {corpus:'custom'}),
            chat: await window.MPLPB.relay(price, {corpus:'custom', mode:'chat'})
        })""", {"role": ROLE, "price": PRICE})
        assert via_api["ask"]["data"]["reader"]["answer_contract"]["text"] == "Architect: Amira Cole."
        assert via_api["chat"]["data"]["response"]["reader"]["answer_contract"]["text"] == "Child ticket price: $4."
        browser.close()
        return {"visible_chat": data, "api": via_api}


if __name__ == "__main__":
    with TemporaryDirectory(prefix="wording-browser-") as tmp:
        root = Path(tmp)
        fixtures(root / "pages", "main")
        app = App(custom=root / "pages", topic_base=root / "topics")
        result = {"browser": chromium_smoke(app), "bridge": asyncio.run(bridge_smoke(app))}
    Path(sys.argv[1]).write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print("Real Chromium and browser bridge verified opening, architect and child pricing routes")
