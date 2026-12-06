"""Observe the manual seam between existing reader and calculator entry points."""
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from playwright.sync_api import sync_playwright

here=Path(__file__).resolve().parent
plan=json.loads((here/"PLAN.json").read_text())
html, out=(Path(value).resolve() for value in sys.argv[1:3])
out.mkdir(mode=0o700)
page_bytes=html.read_bytes()
assert sha256(page_bytes).hexdigest()==plan["calculator_html_sha256"]

def native(label,*params):
    command=[sys.executable,"-B","-m","mplpb_answers",*map(str,params)]
    start=datetime.now(timezone.utc).isoformat()
    p=subprocess.run(command,capture_output=True,timeout=25,check=False)
    (out/f"{label}.stdout").write_bytes(p.stdout)
    (out/f"{label}.stderr").write_bytes(p.stderr)
    (out/f"{label}.command.json").write_text(json.dumps({"argv":command,"started":start,
        "finished":datetime.now(timezone.utc).isoformat(),"exit":p.returncode},indent=2)+"\n")
    assert p.returncode==0
    return p.stdout

manual=[]
for filename, labels in (("supported.utf8",["Starting count: 17 items","Added count: 8 items"]),
                         ("different_unit.utf8",["Starting count: 17 items","Added count: 8 boxes"])):
    src=here/filename
    assert sha256(src.read_bytes()).hexdigest()==plan["source_pins"][filename]
    ledger=out/src.stem
    ledger.mkdir()
    native(f"{src.stem}-write","write",ledger,"--title","Synthetic assembly count","--scope","Source quantities","--body-file",src)
    citations=[]
    for i,field in enumerate(plan["inputs"]["fields"]):
        answer=json.loads(native(f"{src.stem}-ask-{i}","ask",ledger,"Inspect "+field,"--record-id","DOC-0001","--field",field,"--json"))
        assert answer["answer_supported"]
        c=answer["answer_contract"]["claims"][0]["citations"][0]
        saved=(ledger/c["path"]).read_bytes()
        assert c["quote"]==labels[i] and saved.count(c["quote"].encode())==1
        citations.append({"native":c,"saved_page_sha256":sha256(saved).hexdigest()})
    manual.append({"source":src.name,"citations":citations})
(out/"manual-selection.json").write_text(json.dumps({
  "source_findings":manual,"eligible_calculation":"17+8","units":"items",
  "contrast_operator_decision":"Do not combine different units. No calculator call for 8 boxes."},indent=2)+"\n")

with sync_playwright() as p:
    browser=p.chromium.launch(executable_path="/usr/bin/chromium")
    context=browser.new_context()
    local="http://localhost:8765/index.html"
    context.route("**/*",lambda route:route.fulfill(content_type="text/html; charset=utf-8",body=page_bytes)
                  if route.request.url==local else route.abort())
    page=context.new_page()
    requests=[]
    context.on("request",lambda request:requests.append(request.url))
    page.goto(local,wait_until="load",timeout=15_000)
    context.set_offline(True)
    result=page.evaluate("() => ({value: MitchellTech.calculate('17+8'), online: navigator.onLine})")
    result.update(browser=browser.version,requests=requests)
    (out/"browser.json").write_text(json.dumps(result,indent=2)+"\n")
    browser.close()
assert result["value"]["ok"] is True and result["value"]["value"]==25 and not result["online"] and requests==[local]
print(json.dumps(result,indent=2))
