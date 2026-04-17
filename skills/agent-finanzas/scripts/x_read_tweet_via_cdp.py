#!/Users/TonyOpenClaw/.openclaw/venvs/playwright/bin/python
import argparse
import asyncio
import json
from pathlib import Path

from playwright.async_api import async_playwright


async def extract_text(page):
    candidates = [
        "article [data-testid='tweetText']",
        "[data-testid='tweetText']",
        "article",
        "main",
    ]
    parts = []
    for sel in candidates:
        try:
            loc = page.locator(sel)
            count = await loc.count()
            if count > 0:
                for i in range(min(count, 3)):
                    txt = (await loc.nth(i).inner_text()).strip()
                    if txt and txt not in parts:
                        parts.append(txt)
                if parts:
                    break
        except Exception:
            pass
    return "\n\n---\n\n".join(parts)


async def main():
    parser = argparse.ArgumentParser(description="Read a tweet from X using an existing real browser via CDP.")
    parser.add_argument("url")
    parser.add_argument("--cdp-url", default="http://127.0.0.1:9222")
    parser.add_argument("--output-dir", default=str(Path.home() / ".openclaw" / "browser-captures" / "x" / "tweet-read"))
    args = parser.parse_args()

    output_dir = Path(args.output_dir).expanduser().resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp(args.cdp_url)
        context = browser.contexts[0] if browser.contexts else await browser.new_context()
        page = context.pages[0] if context.pages else await context.new_page()
        await page.goto(args.url, wait_until='domcontentloaded')
        await page.wait_for_timeout(6000)
        try:
            await page.locator("article").first.wait_for(timeout=12000)
        except Exception:
            pass
        text = await extract_text(page)
        screenshot = output_dir / 'tweet.png'
        html = output_dir / 'tweet.html'
        txt = output_dir / 'tweet.txt'
        await page.screenshot(path=str(screenshot), full_page=True)
        html.write_text(await page.content(), encoding='utf-8')
        txt.write_text(text, encoding='utf-8')
        result = {
            'url': page.url,
            'title': await page.title(),
            'text': text,
            'screenshot': str(screenshot),
            'html': str(html),
            'txt_file': str(txt),
        }
        (output_dir / 'result.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
        print(json.dumps(result, ensure_ascii=False, indent=2))
        await browser.close()


if __name__ == '__main__':
    asyncio.run(main())
