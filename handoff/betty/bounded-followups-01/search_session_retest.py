import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

sys.path.insert(0, str(Path.cwd()))
from exercise import fixtures, host, write

with TemporaryDirectory(prefix="bf-search-session-") as tmp:
    root = Path(tmp)
    fixtures(root / "sources", "quay")
    write(root / "other", "Morrow Quay", ["Opening time: 08:30."])
    with host(root) as (app, post):
        scope = {"corpus": "custom", "profile": "internal"}
        status, origin = post("chat", dict(scope, message="When does Morrow Quay open?"))
        assert status == 200
        sid = origin["session"]
        built = {"kind": "built", "message": "Built collection from the supplied local fixture.",
                 "context": None, "sources": [], "reasoning": []}
        with patch.object(app, "build_search", return_value=("other", built)) as search:
            status, response = post("chat", dict(scope, session=sid, message="search local fixture"))
        search.assert_called_once()
        old_status, old_slot = post("chat/export", {"session": sid})
        print(json.dumps({"status": status, "response": response, "retained_previous_slot": old_status == 200 and old_slot["chain_intact"]}, indent=2))
        assert status == 200 and response["corpus"] == "other" and response["session"] != sid
        denied_status, denied = post("chat", dict(scope, session=sid, message="And on Sundays?"))
        assert denied_status == 200 and denied["response"]["factual_followup"]["status"] == "anchor_required"
        print(json.dumps({"old_session_followup": denied}, indent=2))
