"""Authorized-sharing fixture with its effective case file included and frozen.

The first runner, protocol, freeze, cases and 13/19 setup result remain untouched.
Native gates and expected outcomes are unchanged. No actual AI Cast is simulated
as if independently run: all seat identities remain declared software fixtures.
"""
import argparse
from pathlib import Path

from tools import open_cast_gates as V1


class AuthorizedSharingFixture(V1.CastFixture):
    def assign(self, seat, instance, executable=False, predecessor=None):
        operations = (['create:task', 'revise:task', 'create:evidence', 'create:claim',
            'create:action', 'create:review', 'revise:review'] + (['execute'] if executable else [])) if seat == 'Betty' else []
        result = self.store.assign(self.host, seat=seat, instance=instance,
            model={'name':'software-fixture','provider':'local-test','version':'1','context_policy_hash':'unknown'},
            contract={'operations':operations,'tools':[V1.OP] if executable else [],
                'scopes':['TASK'],'share_with':['Al'] if seat == 'Betty' else [],
                'profile':'internal','expires_at':10000.0},
            expected_head=self.store.head(self.host)['hash'],continues_work_of=predecessor)
        self.tokens[seat] = result['credential']


def run(output):
    # Change only test-fixture construction and its freeze path, never native code.
    previous_class, previous_home = V1.CastFixture, V1.HOME
    try:
        V1.CastFixture = AuthorizedSharingFixture
        V1.HOME = V1.ROOT / 'evaluation/open-cast-gates/v3'
        return V1.run(output)
    finally:
        V1.CastFixture, V1.HOME = previous_class, previous_home


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',required=True,type=Path)
    raise SystemExit(0 if all(r['passed'] for r in run(parser.parse_args().output)['rows']) else 1)
