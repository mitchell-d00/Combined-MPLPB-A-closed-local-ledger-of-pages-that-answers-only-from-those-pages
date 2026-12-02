"""Chromium end-to-end smoke for the existing live site and a candidate build.

Runs actual JavaScript / Pyodide from the GitHub Pages origin and from the
locally served preview. It never writes to the published site or any shared
browser profile. Each run uses a fresh, isolated browser context.
"""
import argparse
import json
from hashlib import sha256
from contextlib import contextmanager
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import sys
from threading import Thread

from playwright.sync_api import expect, sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

# The sorter and importer must receive precisely the same file bytes.
DOCUMENT_JOURNEY_FILE = {
    'name': 'Print room inventory.md',
    'mimeType': 'text/markdown',
    'buffer': b'Record-ID: PRINT-201\n\nAccession Date: 1895-04-18\n\n'
              b'Crawling comes from dust or grease on the bisque, or a coat put on too thick that cracked as it dried.',
}


@contextmanager
def preview_server(directory):
    handler = partial(SimpleHTTPRequestHandler, directory=str(Path(directory).resolve()))
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    worker = Thread(target=server.serve_forever, daemon=True)
    worker.start()
    try:
        yield "http://127.0.0.1:%s/" % server.server_port
    finally:
        server.shutdown()
        server.server_close()
        worker.join(timeout=5)


def verify_document_workflow(page):
    from playwright.sync_api import expect

    original_corpus = page.locator('#corpus').input_value()
    page.locator('#profile').select_option('internal')
    page.get_by_role('button', name='Use my documents').click()
    page.locator('#collection-name').fill('Browser document smoke')
    page.locator('#collection-form button[type="submit"]').click()
    expect(page.locator('#collection-status')).to_contain_text('Created Browser document smoke', timeout=60000)
    page.locator('#source-file').set_input_files(DOCUMENT_JOURNEY_FILE)
    expect(page.locator('#source-title')).to_have_value('Print room inventory')
    expect(page.locator('#source-url')).to_have_value('')
    page.locator('#source-import').click()
    page.get_by_role('button', name='Review imported source').click(timeout=60000)
    expect(page.locator('#page-dialog .page-text')).to_contain_text('Accession Date: 1895-04-18')
    expect(page.locator('#page-dialog .page-text')).to_contain_text('urn:mplpb:local:')
    source_id = page.locator('#page-dialog .tags .tag').first.inner_text()
    page.get_by_role('button', name='Continue to Strict Ask').click()
    expect(page.locator('#ask-reader-mode')).to_have_value('supported')
    expect(page.locator('#question')).to_be_focused()

    def ask(question, outcome):
        page.locator('#question').fill(question)
        page.locator('#ask-button').click()
        expect(page.locator('#results .outcome')).to_have_text(outcome, timeout=60000)

    def verify_field_answer(question, field, title, source_line, source_id):
        ask(question, 'SUPPORTED ANSWER')
        expect(page.locator('#results .result-head')).to_contain_text(
            f'Verified source field: {field} · {source_id} · internal')
        expect(page.locator('#results .result-head')).not_to_contain_text('no eligible owner')
        expect(page.locator('#results h2').first).to_have_text(title)
        expect(page.locator('#results .text').first).to_contain_text(source_line)
        page.locator('#results [data-page]').first.click()
        expect(page.locator('#page-dialog')).to_be_visible()
        expect(page.locator('#page-dialog .tags .tag').first).to_have_text(source_id)
        expect(page.locator('#page-dialog .page-text')).to_contain_text(source_line)
        page.locator('#close-dialog').click()

    ask('What causes crawling?', 'SUPPORTED ANSWER')
    expect(page.locator('#question-follow-up')).to_be_hidden()
    page.locator('#results [data-page]').first.click()
    expect(page.locator('#page-dialog .page-text')).to_contain_text('Crawling comes from dust or grease on the bisque')
    page.locator('#close-dialog').click()
    verify_field_answer('What is the accession date for record PRINT-201?', 'accession date',
                        'Print room inventory', 'Accession Date: 1895-04-18', source_id)
    ask('What are the accession date and shelf code for record PRINT-201?', 'PARTIAL SOURCE EVIDENCE')
    page.get_by_role('button', name='Inspect matching pages').click()
    expect(page.locator('#question-inspection')).to_contain_text('These page matches carry no answer support.', timeout=60000)
    expect(page.locator('#results .outcome')).to_have_text('PARTIAL SOURCE EVIDENCE')
    expect(page.locator('#results .question-obligations')).to_contain_text('unresolved')
    page.get_by_role('button', name='Edit question').click()
    expect(page.locator('#question')).to_be_focused()
    ask('What year was the crawling report approved?', 'NO SUPPORTED ANSWER')
    page.get_by_role('button', name='Review collection').click()
    expect(page.locator('#page-map')).to_contain_text('Print room inventory')

    page.get_by_role('button', name='Use my documents').click()
    page.locator('#source-title').fill('Print room inspection')
    page.locator('#source-url').fill('https://example.org/print-room-inspection')
    page.locator('#source-text').fill('Record-ID: PRINT-202\n\nInspection Date: 1895-05-02')
    page.locator('#source-import').click()
    page.get_by_role('button', name='Review imported source').click(timeout=60000)
    expect(page.locator('#page-dialog .page-text')).to_contain_text('Inspection Date: 1895-05-02')
    source_id = page.locator('#page-dialog .tags .tag').first.inner_text()
    page.get_by_role('button', name='Continue to Strict Ask').click()
    verify_field_answer('What is the inspection date for record PRINT-202?', 'inspection date',
                        'Print room inspection', 'Inspection Date: 1895-05-02', source_id)
    page.locator('#corpus').select_option(original_corpus)
    print('BROWSER DOCUMENT: pasted source and local file, cited answers, partial, and inspection passed', flush=True)


def verify_sorter_workflow(page):
    from playwright.sync_api import expect

    record_count = page.locator('#record-count').inner_text()
    corpus = page.locator('#corpus').input_value()
    samples = {
        'Studio note.txt': '\ufeffRecord-ID: SORT-201\r\n\r\nThe café opened on 2026-01-05.\r\n'.encode(),
        'Studio revision.md': b'Record-ID: SORT-201\n\nThe opening date was revised.\n',
    }
    samples[DOCUMENT_JOURNEY_FILE['name']] = DOCUMENT_JOURNEY_FILE['buffer']
    page.locator('#sorter-workshop > summary').click()
    page.locator('#sorter-files').set_input_files({
        'name': 'Unsupported.pdf', 'mimeType': 'application/pdf', 'buffer': b'%PDF-sample',
    })
    page.get_by_role('button', name='Preview files').click()
    expect(page.locator('#sorter-status')).to_contain_text('Choose visible UTF-8 text or Markdown', timeout=60_000)
    expect(page.get_by_role('link', name='Download review JSON')).to_be_hidden()
    page.locator('#sorter-files').set_input_files([
        {'name': name, 'mimeType': 'text/plain', 'buffer': body}
        for name, body in samples.items()
    ])
    page.get_by_role('button', name='Preview files').click()
    expect(page.locator('#sorter-status')).to_contain_text('3 files reviewed · 0 possible links', timeout=60_000)
    expect(page.locator('#sorter-preview')).to_contain_text(DOCUMENT_JOURNEY_FILE['name'])
    expect(page.locator('#sorter-preview')).to_contain_text('The café opened')
    page.locator('#sorter-compare').check()
    expect(page.get_by_role('link', name='Download review JSON')).to_be_hidden()
    page.get_by_role('button', name='Preview files').click()
    expect(page.locator('#sorter-links')).to_contain_text('Studio note.txt', timeout=60_000)
    with page.expect_download() as download:
        page.get_by_role('link', name='Download review JSON').click()
    graph = json.loads(download.value.path().read_text())
    assert {s['path']: s['raw_sha256'] for s in graph['sources']} == {
        name: 'sha256:' + sha256(body).hexdigest() for name, body in samples.items()
    }
    assert graph['comparison_performed'] and graph['assessment']['answer_supported'] is False
    expect(page.locator('#record-count')).to_have_text(record_count)
    expect(page.locator('#corpus')).to_have_value(corpus)

    prefix = 'Accession Date: 1895-04-18.\r\n\r\n'
    oversized = 'Start of long paragraph. ' + 'é𐐀' * 4001 + ' End of long paragraph.'
    raw = (prefix + oversized).encode('utf-8')
    page.locator('#sorter-files').set_input_files({
        'name': 'Long paragraph.txt', 'mimeType': 'text/plain', 'buffer': raw,
    })
    page.get_by_role('button', name='Preview files').click()
    expect(page.locator('#sorter-preview')).to_contain_text('Accession Date: 1895-04-18', timeout=60_000)
    expect(page.locator('#sorter-long-excerpts')).to_contain_text('Start of long paragraph.')
    expect(page.locator('#sorter-long-excerpts')).to_contain_text('End of long paragraph.')
    with page.expect_download() as download:
        page.get_by_role('link', name='Download review JSON').click()
    report = json.loads(download.value.path().read_text())
    graph = report['graph']
    review = report['long_paragraph_review']
    assert graph['complete'] is False and 'statement_character_budget' in graph['limits_or_exclusions']
    assert graph['sources'][0]['raw_sha256'] == 'sha256:' + sha256(raw).hexdigest()
    assert review['graph_sha256'] == graph['graph_sha256']
    assert not review['limits_or_exclusions']
    cursor = len(prefix.encode('utf-8'))
    for excerpt in review['excerpts']:
        span = excerpt['span']
        assert span['byte_start'] == cursor and span['source_sha256'] == graph['sources'][0]['raw_sha256']
        assert raw[cursor:span['byte_end']].decode('utf-8') == span['text']
        assert excerpt['kind'] == 'long_paragraph_excerpt' and excerpt['assessment']['answer_supported'] is False
        cursor = span['byte_end']
    assert cursor == len(raw), 'Long paragraph excerpts omitted bytes'
    expect(page.locator('#record-count')).to_have_text(record_count)
    print(f'BROWSER LONG PARAGRAPH: {len(oversized)} characters and {cursor - len(prefix.encode("utf-8"))} exact UTF-8 bytes', flush=True)

    page.get_by_role('button', name='Add a source to my collection').click()
    expect(page.locator('#collection-workshop')).to_have_js_property('open', True)
    print('BROWSER SORTER: excerpts, possible links, exact upload digests, download and explicit import path passed', flush=True)


def verify(page, url, updated):
    errors = []
    npc_report = None
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    print("BROWSER LOAD", "candidate-preview" if updated else "published-live", url, flush=True)
    page.goto(url, wait_until="domcontentloaded", timeout=120000)
    page.wait_for_function(
        "() => document.querySelector('#workspace') && "
        "!document.querySelector('#workspace').hidden",
        timeout=150000)
    assert page.locator("#corpus option").count() >= 3, "corpus picker not populated"
    assert page.evaluate("() => typeof window.MPLPB === 'object'"), "public API not initialized"

    page.locator("[data-view='ask']").first.click()
    page.locator("#corpus").select_option("studio")
    page.locator("#question").fill("What is the glaze firing schedule to cone 04?")
    if updated:
        page.locator("#ask-reader-mode").select_option("supported")
    page.locator("#ask-button").click()
    page.locator("#results .outcome").wait_for(timeout=60000)
    outcome = page.locator("#results .outcome").inner_text()
    assert outcome != "SUPPORTED ANSWER", "unsafe cone 04 answer in strict mode"
    print("BROWSER STRICT:", outcome, flush=True)

    if updated:
        page.locator("#ask-reader-mode").select_option("candidates")
        page.locator("#question").fill(
            "What is the glaze firing schedule for cone 6?")
        page.locator("#ask-button").click()
        page.locator("#results .outcome").wait_for(timeout=60000)
        inspection = page.locator("#results .outcome").inner_text()
        assert inspection != "SUPPORTED ANSWER", "inspection mislabeled as answer"
        assert page.locator("#query-status").inner_text().lower().find(
            "candidate inspection only") >= 0
        print("BROWSER INSPECT:", inspection, flush=True)

        # These bundled examples must open source inspection, not pretend that
        # an unsupported answer is warranted by the finite statement grammar.
        page.locator("#ask-reader-mode").select_option("supported")
        page.locator("#samples [data-sample]").first.click()
        page.wait_for_function(
            "() => document.querySelector('#ask-reader-mode')?.value === 'candidates'",
            timeout=10000)
        page.locator("#results .outcome").wait_for(timeout=60000)
        print("BROWSER SAMPLE: candidate inspection selected", flush=True)

        # A supported answer must not inherit the inspection-only caption.
        page.locator("#corpus").select_option("logic")
        page.locator("#profile").select_option("internal")
        page.locator("#ask-reader-mode").select_option("supported")
        page.locator("#question").fill("What is Dungeons and Dragons?")
        page.locator("#ask-button").click()
        expect(page.locator("#results .outcome")).to_have_text(
            "SUPPORTED ANSWER", timeout=60000)
        expect(page.locator("#results .source-notice")).to_contain_text(
            "Source evidence supporting the answer above")
        expect(page.locator("#results .source-notice")).not_to_contain_text(
            "Candidate pages for inspection only")
        page.locator("#ask-reader-mode").select_option("candidates")
        page.locator("#ask-button").click()
        expect(page.locator("#results .outcome")).to_have_text(
            "CANDIDATE ONLY", timeout=60000)
        expect(page.locator("#results .source-notice")).to_contain_text(
            "Candidate pages for inspection only")
        print("BROWSER CAPTIONS: supported and inspection notices separated", flush=True)

        from tools.browser_researcher_pilot import verify as researcher_journey
        npc_report = researcher_journey(page)
        print('NPC_BROWSER '+json.dumps(npc_report), flush=True)

        verify_sorter_workflow(page)
        verify_document_workflow(page)
        print(f'BROWSER JOURNEY: {page.url} · sorted Print room inventory.md, imported the same file, '
              'and opened its citation for Accession Date: 1895-04-18', flush=True)

        # Persist the toggle immediately, without requiring a chat submission.
        # Exercise both values and a second preference write before reload.
        page.locator("[data-view='chat']").first.click()
        for enabled in (False, True):
            page.locator("#chat-auto-wiki").set_checked(enabled)
            page.locator("#theme").select_option("dark" if not enabled else "light")
            page.reload(wait_until="domcontentloaded")
            page.wait_for_function(
                "() => document.querySelector('#workspace') && "
                "!document.querySelector('#workspace').hidden", timeout=150000)
            page.locator("[data-view='chat']").first.click()
            expect(page.locator("#chat-auto-wiki")).to_be_checked(checked=enabled)
        print("BROWSER PREFERENCES: automatic lookup off/on survives reload", flush=True)

    page.locator("[data-view='chat']").first.click()
    assert page.locator("#chat-mode-chat").count() == 1
    assert page.locator("#chat-mode-serious").count() == 1
    assert page.locator("#chat-scope").count() == 1
    page.locator("[data-view='explore']").first.click()
    assert page.locator("#page-map").count() == 1
    assert not errors, "Browser JavaScript errors: " + repr(errors)
    print("BROWSER PASS", "candidate-preview" if updated else "published-live",
          flush=True)
    return npc_report


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--live-url", required=True)
    parser.add_argument("--preview-dir", help="Built candidate dist/ directory; omit for deployed-live-only checks")
    parser.add_argument("--live-updated", action="store_true",
                        help="Expect the proposed features on the newly deployed public site")
    parser.add_argument("--npc-report", type=Path, help="New output path for completed synthetic browser journeys")
    args = parser.parse_args()
    if args.npc_report and args.npc_report.exists():
        raise FileExistsError('Choose a new NPC report path')
    npc_reports = []
    with sync_playwright() as playwright:
        try:
            browser = playwright.chromium.launch(channel="chrome", headless=True,
                                                  args=["--no-sandbox", "--disable-dev-shm-usage"])
        except Exception:
            browser = playwright.chromium.launch(headless=True,
                                                  args=["--no-sandbox", "--disable-dev-shm-usage"])
        try:
            for url, updated in ((args.live_url, args.live_updated),):
                context = browser.new_context(ignore_https_errors=False)
                try:
                    result = verify(context.new_page(), url, updated)
                    if result:
                        npc_reports.append(result)
                finally:
                    context.close()
            if args.preview_dir:
                with preview_server(args.preview_dir) as url:
                    context = browser.new_context(ignore_https_errors=False)
                    try:
                        result = verify(context.new_page(), url, True)
                        if result:
                            npc_reports.append(result)
                    finally:
                        context.close()
        finally:
            browser.close()
    if args.npc_report:
        args.npc_report.parent.mkdir(parents=True, exist_ok=True)
        with args.npc_report.open('x', encoding='utf-8') as stream:
            stream.write(json.dumps({'synthetic': True, 'journeys': npc_reports}, indent=2)+'\n')


if __name__ == "__main__":
    main()
