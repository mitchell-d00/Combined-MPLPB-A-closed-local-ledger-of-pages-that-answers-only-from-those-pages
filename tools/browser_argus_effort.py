"""Touch-emulated Argus form smoke against an isolated native ledger; no live-site writes."""
import argparse,json,sys,threading,tempfile
from pathlib import Path
from http.server import ThreadingHTTPServer
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from tools.compare_argus_effort import fixture, QUESTION
from tools.ledger_ui import App, handler
from playwright.sync_api import sync_playwright,expect
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output',type=Path,required=True)
parser.add_argument('--browser-executable')
args=parser.parse_args()
out=args.output;out.mkdir(parents=True,exist_ok=True)
with tempfile.TemporaryDirectory(prefix='argus-touch-') as directory:
 folder=Path(directory);root=folder/'ledger';fixture(root,'chain',18)
 app=App(custom=root,topic_base=folder/'topics')
 server=ThreadingHTTPServer(('127.0.0.1',0),handler(app));thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
 try:
  with sync_playwright() as p:
   browser=p.chromium.launch(headless=True,**({'executable_path':args.browser_executable} if args.browser_executable else {}))
   context=browser.new_context(viewport={'width':820,'height':1180},device_scale_factor=1,has_touch=True,is_mobile=True)
   page=context.new_page();errors=[];page.on('pageerror',lambda error:errors.append(str(error)))
   page.goto(f'http://127.0.0.1:{server.server_port}',wait_until='domcontentloaded')
   page.wait_for_function("document.querySelector('#corpus option[value=custom]')")
   page.select_option('#corpus','custom');page.locator('[data-view="ask"]').first.tap()
   expect(page.locator('#ask-effort')).to_have_value('standard')
   page.select_option('#ask-reader-mode','candidates');expect(page.locator('#ask-effort')).to_be_disabled()
   page.select_option('#ask-reader-mode','supported');expect(page.locator('#ask-effort')).to_be_enabled()
   page.select_option('#ask-effort','argus');page.fill('#question',QUESTION);page.locator('#ask-button').tap()
   expect(page.locator('#query-status')).to_contain_text('Argus is inspecting')
   expect(page.locator('#results')).to_contain_text('15 records inspected',timeout=60000)
   expect(page.locator('#results')).to_contain_text('Dates declared by the inspected records')
   expect(page.locator('#results')).to_contain_text('The Strict result above is unchanged')
   page.locator('#ask-effort').scroll_into_view_if_needed();page.screenshot(path=str(out/'touch-820.png'),full_page=True)
   nooverflow=page.evaluate('document.documentElement.scrollWidth')<=page.viewport_size['width']
   page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(out/'touch-390.png'),full_page=True)
   smalloverflow=page.evaluate('document.documentElement.scrollWidth')<=page.viewport_size['width']
   assert nooverflow and smalloverflow,(nooverflow,smalloverflow)
   assert page.locator('#ask-reader-mode').bounding_box()['x']+page.locator('#ask-reader-mode').bounding_box()['width']<=390
   assert page.locator('#ask-effort').bounding_box()['x']+page.locator('#ask-effort').bounding_box()['width']<=390
   assert not errors,errors
   (out/'touch-ui.json').write_text(json.dumps({'touch_emulation':'Chromium; not physical iPad/Safari','viewports':[820,390],'argus_sources_displayed':15,'standard_default':True,'mode_constraints':True,'no_horizontal_overflow':True,'layout_oracle':'scrollWidth compared with configured viewport width, plus both select bounding boxes','page_errors':errors,'status':'passed'},indent=2)+'\n')
   context.close();browser.close()
 finally:server.shutdown();server.server_close();thread.join()
print('PASS touch-emulated browser: Argus selection, Strict separation, results and responsive layouts')
