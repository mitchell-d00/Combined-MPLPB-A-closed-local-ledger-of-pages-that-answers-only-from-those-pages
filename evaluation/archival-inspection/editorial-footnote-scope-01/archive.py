"""Build the scope candidate by replacing only its two native modules."""
import argparse
from hashlib import sha256
from pathlib import Path
import subprocess
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


BASELINE_SHA256 = '85b7b310a2d71c06693f7f19117cefe180cc4b3674fa9731609cda236210c9a9'
MODULES = ('mplpb_answers/editorial_annotations.py',
           'mplpb_answers/documentary_editorial_pointer.py')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('baseline', type=Path)
    p.add_argument('candidate')
    p.add_argument('output', type=Path)
    a = p.parse_args()
    assert sha256(a.baseline.read_bytes()).hexdigest() == BASELINE_SHA256
    with ZipFile(a.baseline) as z:
        baseline = {item: z.read(item) for item in z.namelist()}
    candidate = dict(baseline)
    for name in MODULES:
        candidate[name] = subprocess.check_output(['git','show',f'{a.candidate}:{name}'])
    assert {name for name in baseline if baseline[name] != candidate[name]} == set(MODULES)
    with ZipFile(a.output, 'x') as z:
        for name, raw in sorted(candidate.items()):
            member = ZipInfo(name)
            member.compress_type = ZIP_DEFLATED
            z.writestr(member, raw)
    with ZipFile(a.output) as z:
        assert z.testzip() is None and all(z.read(name) == raw for name, raw in candidate.items())
    print(sha256(a.output.read_bytes()).hexdigest())


if __name__ == '__main__':
    main()
