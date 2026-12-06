# Argus acceptance plan

Starting head 6f2e493d3c04e60617f86d8f2e1e300251b3e606. Janus's verified
artifact and both required exact-head checks are recorded on draft #259.

Use the existing read-only Argus watcher CLI with base
97231bec37df2d40beaece2489015214c94009a7 and starting head, selecting
argus-pr-watch. Follow its dependency on Gremlin to the source-basis evidence
test_tools/argus.py. Expect a matching digest from the exact head, independently
reread from the Git blob. This establishes the checked bytes only.

Build a disposable committed fixture with one relationship and an ordinary
text witness. In a second commit change the witness while retaining its
recorded digest. In a third commit remove the witness. The same CLI must
return stale and unavailable, respectively. The comparison must leave all
revisions unchanged. These inputs are new synthetic data and do not restart
the original Argus experiment or inspect held packets.

If the baseline passes, preserve the product as a no-change candidate. Repeat
from a verified scoped source extraction and run the existing focused test
suite. Return first results and exact candidate pins with the public evidence.
