"""Check the neutral preparation checkpoint with no packet or private material."""
import json
from pathlib import Path
import re

record=json.loads(Path(__file__).with_name("SETUP.json").read_text())
for key in ("note_pin","study_base","method_pin"):
    assert re.fullmatch("[a-f0-9]{40}",record[key])
for pin in [*record["commitments"].values(),*record["public_code_sha256"].values()]:
    assert re.fullmatch("[a-f0-9]{64}",pin)
assert record["synthetic_cases"]==6 and record["pass_threshold"]=={"judgments":6,"citation_sets":6}
assert record["phase"]=="awaiting-subject" and record["next_authorized_role"]=="subject"
checks=record["setup_checks"]
assert checks["actual_subject_claims"]==0 and checks["actual_subject_store_version"]==1
assert checks["same_host_dummy_subject_version"]==2 and checks["same_host_dummy_judge_version"]==3
assert checks["same_host_dummy_duplicate_rejected"] and checks["same_host_dummy_resume"]
assert checks["dummy_wrong_role_key_denied"] and checks["fresh_workspace_route"]=="UNVERIFIED"
assert record["subject_execution"]==record["semantic_scores"]=="NOT_RUN"
assert record["judge_archive"]=="PENDING_SEALED_FIRST_RETURNS"
assert record["reveal"]=="NOT_AUTHORIZED"
print("Neutral checkpoint verified. No private packet read and no role action dispatched.")
