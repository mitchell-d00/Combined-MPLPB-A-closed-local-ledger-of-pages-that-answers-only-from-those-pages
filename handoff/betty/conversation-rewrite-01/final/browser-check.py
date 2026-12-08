import asyncio,json,hashlib,threading,http.server,functools,traceback
from pathlib import Path
from playwright.async_api import async_playwright
root=Path('/workspace/conversation-rewrite-browser')
async def main():
 report={'tested_commit':'19f124209b07b3676ebc718639b86014fbd8afc8','scope':'One local Chromium context; localhost setup then offline before product operations; same-operator smoke, not independent coverage','network':[],'passed':False}
 server=http.server.ThreadingHTTPServer(('127.0.0.1',8768),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(root)))
 threading.Thread(target=server.serve_forever,daemon=True).start()
 try:
  async with async_playwright() as p:
   browser=await p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
   ctx=await browser.new_context()
   ctx.on('request',lambda r:report['network'].append(r.url))
   page=await ctx.new_page()
   await page.goto('http://127.0.0.1:8768/MPLPB.html',wait_until='load',timeout=60000)
   await ctx.set_offline(True)
   await page.wait_for_function('typeof MPLPB!=="undefined"')
   report['ready']=await page.evaluate('MPLPB.ready()')
   assert report['ready']['ok']
   report['api']=await page.evaluate('''async()=>{const must=r=>{if(!r.ok)throw Error(JSON.stringify(r));return r.data;};const c=must(await MPLPB.createCollection('Wording browser check'));must(await MPLPB.importSource({corpus:c.corpus,title:'Willow Gallery',url:'https://example.org/willow',text:'Name: Willow Gallery\\n\\nOpening time: 09:15.\\n\\nClosing time: 18:30.\\n\\nDirector: Mira Vale.'}));const rows=[];for(const q of ['Who is the director of Willow Gallery?','When does Willow Gallery close?','Opening hours for Willow Gallery?','What is the capital of France?'])rows.push({q,result:must(await MPLPB.query(q,{corpus:c.corpus}))});return {corpus:c.corpus,rows};}''')
   rows=report['api']['rows'];assert all(r['result']['reader']['kind']=='return' for r in rows[:3]);assert rows[3]['result']['reader']['kind']=='not_in_corpus'
   await page.evaluate('async key=>{await refreshCollections(key);document.querySelector(\'[data-view="chat"]\').click();}',report['api']['corpus'])
   await page.locator('#chat-scope').select_option([report['api']['corpus']])
   await page.locator('#chat-load-selected').click()
   await page.wait_for_function('!document.querySelector("#chat-send").disabled',timeout=60000)
   await page.locator('#chat-input').fill('Who is the director of Willow Gallery?')
   await page.locator('#chat-send').click()
   await page.wait_for_function('!document.querySelector("#chat-send").disabled',timeout=60000)
   report['visible_text']=await page.locator('#chat-messages').inner_text()
   report['visible_status']=await page.locator('#chat-status').inner_text()
   assert 'Director: Mira Vale.' in report['visible_text'], report['visible_text']
   await page.screenshot(path=str(root/'chat.png'),full_page=True)
   assert not [u for u in report['network'] if u.startswith(('http:','https:')) and not u.startswith('http://127.0.0.1:8768/')]
   report['passed']=True
   await browser.close()
 except Exception as e:report.update(error=str(e),traceback=traceback.format_exc())
 finally:
  server.shutdown();report['html_sha256']=hashlib.sha256((root/'MPLPB.html').read_bytes()).hexdigest();(root/'browser-report.json').write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps({k:v for k,v in report.items() if k in ('passed','error','visible_status','html_sha256')}))
 if not report['passed']:raise SystemExit(1)
asyncio.run(main())
