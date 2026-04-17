#!/Users/TonyOpenClaw/.openclaw/venvs/playwright/bin/python
import argparse
import asyncio
import json
from pathlib import Path

from playwright.async_api import async_playwright

START_URL = "https://iol.invertironline.com/MiCuenta/EstadoCuenta"
PORTFOLIO_SELECTORS = [
    "text=/Mi Portafolio/i",
    "text=/Portafolio/i",
    "a:has-text('Mi Portafolio')",
    "a:has-text('Portafolio')",
    "button:has-text('Mi Portafolio')",
    "button:has-text('Portafolio')",
]


async def main():
    parser = argparse.ArgumentParser(description="Navigate from IOL account page to portfolio using UI clicks, read-only.")
    parser.add_argument("--profile-dir", default=str(Path.home() / ".openclaw" / "playwright-profile"), help="Persistent browser profile directory")
    parser.add_argument("--start-url", default=START_URL, help="Initial page URL")
    parser.add_argument("--output-dir", default=str(Path.home() / ".openclaw" / "browser-captures" / "investironline" / "portfolio-nav"), help="Directory for artifacts")
    parser.add_argument("--wait-ms", type=int, default=10000, help="Milliseconds to wait after load/click")
    args = parser.parse_args()

    output_dir = Path(args.output_dir).expanduser().resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    async with async_playwright() as p:
        context = await p.chromium.launch_persistent_context(
            user_data_dir=str(Path(args.profile_dir).expanduser().resolve()),
            headless=True,
            viewport={"width": 1440, "height": 2600},
        )
        page = context.pages[0] if context.pages else await context.new_page()
        await page.goto(args.start_url, wait_until="domcontentloaded")
        await page.wait_for_timeout(args.wait_ms)

        clicked_selector = None
        errors = []
        for sel in PORTFOLIO_SELECTORS:
            try:
                loc = page.locator(sel).first
                if await loc.count() > 0:
                    await loc.scroll_into_view_if_needed(timeout=3000)
                    await loc.click(timeout=5000)
                    await page.wait_for_timeout(args.wait_ms)
                    clicked_selector = sel
                    break
            except Exception as exc:
                errors.append({"selector": sel, "error": str(exc)})

        title = await page.title()
        current_url = page.url
        body_text = await page.locator("body").inner_text()
        html = await page.content()

        screenshot_path = output_dir / "portfolio-nav.png"
        html_path = output_dir / "portfolio-nav.html"
        text_path = output_dir / "portfolio-nav.txt"
        json_path = output_dir / "portfolio-nav.json"

        await page.screenshot(path=str(screenshot_path), full_page=True)
        html_path.write_text(html, encoding="utf-8")
        text_path.write_text(body_text, encoding="utf-8")

        result = {
            "clicked_selector": clicked_selector,
            "title": title,
            "url": current_url,
            "screenshot": str(screenshot_path),
            "html": str(html_path),
            "text": str(text_path),
            "errors": errors,
        }
        json_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        print(json.dumps(result, ensure_ascii=False, indent=2))
        await context.close()


if __name__ == "__main__":
    asyncio.run(main())
