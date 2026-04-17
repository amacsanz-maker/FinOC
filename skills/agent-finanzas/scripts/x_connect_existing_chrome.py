#!/Users/TonyOpenClaw/.openclaw/venvs/playwright/bin/python
import argparse
import asyncio
import json
import urllib.request
from pathlib import Path

from playwright.async_api import async_playwright


def fetch_json(url: str):
    with urllib.request.urlopen(url, timeout=10) as r:
        return json.loads(r.read().decode('utf-8'))


async def detect_state(page):
    selectors = [
        "[data-testid='AppTabBar_Home_Link']",
        "a[href='/home']",
        "text=/For you/i",
        "text=/Para ti/i",
    ]
    for sel in selectors:
        try:
            if await page.locator(sel).count() > 0:
                return "account"
        except Exception:
            pass
    return "unknown"


async def main():
    parser = argparse.ArgumentParser(description="Connect Playwright to an existing Chrome instance via CDP and verify X session.")
    parser.add_argument("--cdp-url", default="http://127.0.0.1:9222", help="Chrome DevTools endpoint")
    parser.add_argument("--target-url", default="https://x.com/home", help="URL to open/check")
    parser.add_argument("--output-dir", default=str(Path.home() / ".openclaw" / "browser-captures" / "x" / "chrome-cdp-verify"), help="Directory for artifacts")
    args = parser.parse_args()

    output_dir = Path(args.output_dir).expanduser().resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    version = fetch_json(args.cdp_url.rstrip('/') + '/json/version')

    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp(args.cdp_url)
        context = browser.contexts[0] if browser.contexts else await browser.new_context()
        page = context.pages[0] if context.pages else await context.new_page()
        await page.goto(args.target_url, wait_until='domcontentloaded')
        await page.wait_for_timeout(5000)
        state = await detect_state(page)
        screenshot = output_dir / 'verify.png'
        html = output_dir / 'verify.html'
        text = output_dir / 'verify.txt'
        await page.screenshot(path=str(screenshot), full_page=True)
        html.write_text(await page.content(), encoding='utf-8')
        try:
            body_text = await page.locator('body').inner_text()
        except Exception:
            body_text = ''
        text.write_text(body_text, encoding='utf-8')
        result = {
            'ok': state == 'account',
            'state': state,
            'title': await page.title(),
            'url': page.url,
            'browser_version': version,
            'screenshot': str(screenshot),
            'html': str(html),
            'text': str(text),
        }
        result_path = output_dir / 'result.json'
        result_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
        print(json.dumps(result, ensure_ascii=False, indent=2))
        await browser.close()


if __name__ == '__main__':
    asyncio.run(main())
