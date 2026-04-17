#!/Users/TonyOpenClaw/.openclaw/venvs/playwright/bin/python
import argparse
import asyncio
import json
from pathlib import Path

from playwright.async_api import async_playwright

PORTFOLIO_URL = "https://iol.invertironline.com/MiCuenta/Portafolio"

TEXT_HINTS = [
    "portafolio",
    "mi portafolio",
    "tenencias",
    "detalle",
    "rendimiento",
    "resultado",
    "saldo",
    "bonos",
    "acciones",
    "cedears",
    "fci",
    "obligaciones negociables",
    "cantidad",
    "valuación",
]

CLICK_CANDIDATES = [
    "text=/Mi Portafolio/i",
    "text=/Portafolio/i",
    "a:has-text('Mi Portafolio')",
    "a:has-text('Portafolio')",
]


async def main():
    parser = argparse.ArgumentParser(description="Read IOL portfolio in read-only mode and save evidence.")
    parser.add_argument("--profile-dir", default=str(Path.home() / ".openclaw" / "playwright-profile"), help="Persistent browser profile directory")
    parser.add_argument("--url", default=PORTFOLIO_URL, help="Portfolio URL")
    parser.add_argument("--output-dir", default=str(Path.home() / ".openclaw" / "browser-captures" / "investironline" / "portfolio-read"), help="Directory for artifacts")
    parser.add_argument("--wait-ms", type=int, default=10000, help="Milliseconds to wait after load")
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

        await page.goto(args.url, wait_until="domcontentloaded")
        await page.wait_for_timeout(args.wait_ms)

        body_text = (await page.locator("body").inner_text()).strip()
        lowered = body_text.lower()

        if not any(hint in lowered for hint in TEXT_HINTS):
            for sel in CLICK_CANDIDATES:
                try:
                    loc = page.locator(sel).first
                    if await loc.count() > 0:
                        await loc.click(timeout=3000)
                        await page.wait_for_timeout(args.wait_ms)
                        body_text = (await page.locator("body").inner_text()).strip()
                        lowered = body_text.lower()
                        if any(hint in lowered for hint in TEXT_HINTS):
                            break
                except Exception:
                    continue

        title = await page.title()
        current_url = page.url
        html = await page.content()

        screenshot_path = output_dir / "portfolio.png"
        html_path = output_dir / "portfolio.html"
        text_path = output_dir / "portfolio.txt"
        json_path = output_dir / "portfolio.json"

        await page.screenshot(path=str(screenshot_path), full_page=True)
        html_path.write_text(html, encoding="utf-8")
        text_path.write_text(body_text, encoding="utf-8")

        result = {
            "title": title,
            "url": current_url,
            "screenshot": str(screenshot_path),
            "html": str(html_path),
            "text": str(text_path),
            "contains_hints": {hint: (hint in lowered) for hint in TEXT_HINTS},
        }
        json_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        print(json.dumps(result, ensure_ascii=False, indent=2))

        await context.close()


if __name__ == "__main__":
    asyncio.run(main())
