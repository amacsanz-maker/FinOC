#!/usr/bin/env python3
import argparse
import asyncio
from pathlib import Path

try:
    from playwright.async_api import async_playwright
except Exception:
    async_playwright = None


async def main():
    parser = argparse.ArgumentParser(description="Open a page with Playwright using a persistent profile and save evidence.")
    parser.add_argument("url", help="URL to open")
    parser.add_argument("--profile-dir", default=str(Path.home() / ".openclaw" / "playwright-profile"), help="Persistent browser profile directory")
    parser.add_argument("--output-dir", default="./browser-output", help="Directory to store screenshot and HTML")
    parser.add_argument("--wait-ms", type=int, default=8000, help="Milliseconds to wait after load")
    parser.add_argument("--headless", action="store_true", help="Run headless")
    args = parser.parse_args()

    if async_playwright is None:
        raise SystemExit("Playwright no está disponible en este entorno. Instálalo en el runtime que vaya a ejecutar este script.")

    output_dir = Path(args.output_dir).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    screenshot_path = output_dir / "page.png"
    html_path = output_dir / "page.html"

    async with async_playwright() as p:
        context = await p.chromium.launch_persistent_context(
            user_data_dir=str(Path(args.profile_dir).resolve()),
            headless=args.headless,
            viewport={"width": 1440, "height": 2200},
        )
        page = context.pages[0] if context.pages else await context.new_page()
        await page.goto(args.url, wait_until="domcontentloaded")
        await page.wait_for_timeout(args.wait_ms)
        await page.screenshot(path=str(screenshot_path), full_page=True)
        html = await page.content()
        html_path.write_text(html, encoding="utf-8")
        title = await page.title()
        print(f"TITLE: {title}")
        print(f"SCREENSHOT: {screenshot_path}")
        print(f"HTML: {html_path}")
        await context.close()


if __name__ == "__main__":
    asyncio.run(main())
