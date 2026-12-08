"""Check the visible desktop chat and JS API through the local production host."""
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from playwright.sync_api import expect, sync_playwright

from exercise import fixtures, host, write

FIRST = "When does Morrow Quay open?"
SECOND = "And on Sundays?"


def smoke(output):
    with TemporaryDirectory(prefix="bf-chromium-") as temp:
        root = Path(temp)
        fixtures(root / "sources", "quay")
        write(root / "other", "Morrow Quay", ["Opening time: 08:30."])
        with host(root) as (_, post), sync_playwright() as playwright:
            browser = playwright.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
            page = browser.new_page()
            page.add_init_script("localStorage.setItem('mplpb-guide-choice', 'skipped')")
            page.route("**/*", lambda route: route.continue_() if route.request.url.startswith(post.origin + "/")
                       else route.abort())
            page.goto(post.origin, wait_until="domcontentloaded")
            page.locator("#corpus option[value=custom]").wait_for(state="attached")
            page.locator("#corpus").select_option("custom")
            page.locator('button[data-view="chat"]').click()
            page.locator("#chat-mode-serious").click()
            expect(page.locator("#chat-mode")).to_contain_text("Serious mode · 1 MPLPB loaded")

            def send(message):
                page.locator("#chat-input").fill(message)
                with page.expect_response(lambda r: r.url.endswith("/api/chat")) as received:
                    page.locator("#chat-send").click()
                body = received.value.json()
                assert received.value.status == 200, body
                expect(page.locator("#chat-send")).to_be_enabled()
                return body

            first = send(FIRST)
            second = send(SECOND)
            interpretation = second["response"]["factual_followup"]
            expected = "When does Morrow Quay open on Sundays?"
            assert interpretation["expanded_question"] == expected
            assert "Sunday opening time: 09:45." == second["response"]["reader"]["answer_contract"]["text"]
            visible = page.locator("#chat-messages").get_by_text("Expanded question: " + expected, exact=False)
            visible.wait_for()
            assert "Sunday opening time: 09:45." in visible.inner_text()
            refreshed = send(FIRST)
            page.locator("#profile").select_option("external")
            page.locator("#profile").select_option("internal")
            cleared = send(SECOND)
            assert cleared["response"]["factual_followup"]["status"] == "anchor_required"
            api = page.evaluate("""async ({first, second}) => {
                const a = await window.MPLPB.relay(first, {corpus:'custom', mode:'chat'});
                const b = await window.MPLPB.relay(second, {corpus:'custom', mode:'chat', session:a.data.session});
                return {a, b};
            }""", {"first": FIRST, "second": SECOND})
            assert api["b"]["ok"] and api["b"]["data"]["response"]["factual_followup"]["expanded_question"] == expected
            Path(output).write_text(json.dumps({"ui": [first, second, refreshed, cleared], "api": api}, indent=2) + "\n")
            browser.close()


if __name__ == "__main__":
    smoke(sys.argv[1])
