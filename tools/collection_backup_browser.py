"""Actual standalone two-context offline 9B qualification; no model or live source calls."""
import argparse
import asyncio
import json
from pathlib import Path
import traceback
from playwright.async_api import async_playwright


async def run(html, output, setup_url):
    output.mkdir(parents=True,exist_ok=True)
    report={'scope':'Two isolated Chromium contexts on one machine; localhost HTML setup, then offline before every product operation; no independent participants','network':[],'console':[],'stages':[],'passed':False}
    try:
        async with async_playwright() as p:
            browser=await p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
            async def open_page(context,label):
                context.on('request',lambda r:report['network'].append({'context':label,'url':r.url,'method':r.method}))
                page=await context.new_page()
                page.on('console',lambda m:report['console'].append({'context':label,'type':m.type,'text':m.text[:1000]}))
                page.on('pageerror',lambda e:report['console'].append({'context':label,'error':str(e)}))
                await context.set_offline(False)  # Only the retained localhost HTML setup.
                await page.goto(setup_url,wait_until='load',timeout=60000)
                await context.set_offline(True)
                await page.wait_for_function('typeof MPLPB!=="undefined"',timeout=30000)
                ready=await page.evaluate('MPLPB.ready()'); assert ready['ok'],ready
                report['stages'].append({'stage':label+' ready','receipt':ready})
                return page
            source=await browser.new_context(accept_downloads=True,offline=False)
            page=await open_page(source,'exporter')
            prepared=await page.evaluate('''async()=>{
              const must=r=>{if(!r.ok)throw Error(JSON.stringify(r));return r.data;};
              const created=must(await MPLPB.createCollection('Portable café'));
              for(const [title,url,text] of [
                ['Café Orchid','https://example.org/cafe','Type: synthetic café\\nLocation: Zürich\\nColor: amber'],
                ['Café Orchid','https://example.org/cafe','Type: synthetic café\\nLocation: Zürich\\nColor: violet'],
                ['Beacon','https://example.org/beacon','Type: synthetic beacon\\nLocation: Oslo']])
                must(await MPLPB.importSource({corpus:created.corpus,title,url,text}));
              const ordinary=must(await MPLPB.query('What is the color of Café Orchid?',{corpus:created.corpus}));
              const inventory=must(await MPLPB.listPages({corpus:created.corpus}));
              const current=inventory.pages.find(r=>r.eligible&&r.title==='Café Orchid');
              const question='What is the color for record '+current.id+'?';
              const query=must(await MPLPB.query(question,{corpus:created.corpus}));
              const absent=must(await MPLPB.query('What is the population of Café Orchid?',{corpus:created.corpus}));
              const external=must(await MPLPB.query('What is the color of Café Orchid?',{corpus:created.corpus,profile:'external'}));
              const backup=must(await MPLPB.exportCollection({corpus:created.corpus}));
              return {created,ordinary,question,query,absent,external,backup};
            }''')
            (output/'source.json').write_text(json.dumps(prepared,ensure_ascii=False,indent=2)+'\n')
            await page.evaluate('''async key=>{await refreshCollections(key);document.querySelector('[data-view="explore"]').click();document.querySelector('#collection-workshop').open=true;document.querySelector('#collection-backup').open=true;}''',prepared['created']['corpus'])
            async with page.expect_download(timeout=60000) as download_info: await page.locator('#collection-export').click()
            download=await download_info.value
            await download.save_as(output/'downloaded-backup.json')
            original=json.loads((output/'downloaded-backup.json').read_bytes())
            assert original==prepared['backup'],'UI download differs from page API'
            await page.screenshot(path=str(output/'exporter.png'),full_page=True)
            await source.close()  # Exporter is closed before destination exists.
            report['stages'].append({'stage':'exporter closed before restore','members':len(original['content']['files'])})
            destination=await browser.new_context(accept_downloads=True,offline=False)
            page=await open_page(destination,'restorer')
            await page.evaluate('''()=>{document.querySelector('[data-view="explore"]').click();document.querySelector('#collection-workshop').open=true;document.querySelector('#collection-backup').open=true;}''')
            await page.locator('#collection-backup-file').set_input_files(output/'downloaded-backup.json')
            await page.locator('#collection-restore').click()
            await page.wait_for_function("document.querySelector('#collection-backup-status').textContent.startsWith('Restored ') || document.querySelector('#collection-backup-status').textContent.startsWith('Restore refused')",timeout=120000)
            status=await page.locator('#collection-backup-status').inner_text()
            assert status.startswith('Restored '),status
            key=prepared['created']['corpus']
            async def inspect(page):
                return await page.evaluate('''async ({key,question})=>{
                  const q=await MPLPB.query(question,{corpus:key});
                  const absent=await MPLPB.query('What is the population of Café Orchid?',{corpus:key});
                  const external=await MPLPB.query('What is the color of Café Orchid?',{corpus:key,profile:'external'});
                  const backup=await MPLPB.exportCollection({corpus:key});
                  return {query:q,absent,external,backup};
                }''',{'key':key,'question':prepared['question']})
            restored=await inspect(page)
            (output/'restored.json').write_text(json.dumps(restored,ensure_ascii=False,indent=2)+'\n')
            assert restored['backup']['ok'] and restored['backup']['data']==original,'Restored original bytes differ'
            for kind in ('query','absent','external'):
                assert restored[kind]['ok'],restored[kind]
                assert restored[kind]['data']['reader']==prepared[kind]['reader'],kind+' reader differs'
            assert prepared['ordinary']['reader']['kind']=='not_in_corpus','Original ordinary question changed'
            assert restored['query']['data']['reader']['kind']=='return','Exact field answer not supported'
            assert restored['absent']['data']['reader']['kind']=='not_in_corpus','Absent field not refused'
            assert restored['external']['data']['reader']['kind']=='not_in_corpus','External delivery not withheld'
            collision=await page.evaluate('b=>MPLPB.restoreCollection(b)',original)
            assert not collision['ok'] and 'collision' in collision['error'],collision
            report['stages'].append({'stage':'UI restore and original bytes/cited answers/refusals','status':status,'collision':collision})
            await page.screenshot(path=str(output/'restorer.png'),full_page=True)
            await page.close()
            page=await open_page(destination,'reopened')
            reopened=await inspect(page)
            assert reopened['backup']['ok'] and reopened['backup']['data']==original,'Reopened durable backup differs'
            (output/'reopened.json').write_text(json.dumps(reopened,ensure_ascii=False,indent=2)+'\n')
            report['stages'].append({'stage':'new page and worker reopened durable destination','passed':True})
            assert not [r for r in report['network'] if r['url'].startswith(('http:','https:')) and not r['url'].startswith(setup_url.rsplit('/',1)[0]+'/')], 'Unexpected external network request'
            await destination.close(); await browser.close()
            report['passed']=True
    except BaseException as exc:
        report['error']=str(exc);report['traceback']=traceback.format_exc()
        raise
    finally:
        (output/'browser-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('html',type=Path);parser.add_argument('output',type=Path);parser.add_argument('--setup-url',required=True);args=parser.parse_args()
    asyncio.run(run(args.html,args.output,args.setup_url))
