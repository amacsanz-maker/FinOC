#!/Users/TonyOpenClaw/.openclaw/venvs/playwright/bin/python
import argparse
import asyncio
import json
import re
from pathlib import Path
from urllib.parse import urlparse

from playwright.async_api import async_playwright

DEFAULT_URL = "https://www.investironline.com/"

SELECTOR_CANDIDATES = {
    "saldo": [
        "text=/saldo/i",
        "text=/saldo total/i",
        "text=/patrim[oó]nio/i",
        "text=/total em conta/i",
    ],
    "posiciones": [
        "text=/posi[cç][oõ]es/i",
        "text=/carteira/i",
        "text=/cust[oó]dia/i",
        "text=/meus ativos/i",
    ],
    "ordenes": [
        "text=/ordens/i",
        "text=/ordens em aberto/i",
        "text=/ordens abertas/i",
    ],
    "movimientos": [
        "text=/movimenta[cç][aã]o/i",
        "text=/extrato/i",
        "text=/lan[cç]amentos/i",
    ],
}


def safe_slug(text: str) -> str:
    text = text.strip().lower()
    text = re.sub(r"https?://", "", text)
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-") or "page"


async def try_markers(page, output_dir: Path):
    results = {}
    for key, selectors in SELECTOR_CANDIDATES.items():
        found = False
        for selector in selectors:
            try:
                loc = page.locator(selector).first
                if await loc.count() > 0:
                    try:
                        await loc.scroll_into_view_if_needed(timeout=2000)
                    except Exception:
                        pass
                    clip_path = output_dir / f"marker-{key}.png"
                    try:
                        await loc.screenshot(path=str(clip_path))
                        results[key] = {"found": True, "selector": selector, "screenshot": str(clip_path)}
                    except Exception:
                        results[key] = {"found": True, "selector": selector, "screenshot": None}
                    found = True
                    break
            except Exception:
                continue
        if not found:
            results[key] = {"found": False}
    return results


async def main():
    parser = argparse.ArgumentParser(description="Capture Investir Online with persistent Playwright profile.")
    parser.add_argument("--url", default=DEFAULT_URL, help="URL to open")
    parser.add_argument("--profile-dir", default=str(Path.home() / ".openclaw" / "playwright-profile"), help="Persistent browser profile directory")
    parser.add_argument("--output-root", default=str(Path.home() / ".openclaw" / "browser-captures" / "investironline"), help="Root output directory")
    parser.add_argument("--wait-ms", type=int, default=12000, help="Milliseconds to wait after load")
    parser.add_argument("--headless", action="store_true", help="Run headless")
    args = parser.parse_args()

    parsed = urlparse(args.url)
    slug = safe_slug(parsed.netloc + parsed.path)
    output_dir = Path(args.output_root).expanduser().resolve() / slug
    output_dir.mkdir(parents=True, exist_ok=True)

    screenshot_path = output_dir / "page.png"
    html_path = output_dir / "page.html"
    text_path = output_dir / "page.txt"
    meta_path = output_dir / "capture.json"

    async with async_playwright() as p:
        context = await p.chromium.launch_persistent_context(
            user_data_dir=str(Path(args.profile_dir).expanduser().resolve()),
            headless=args.headless,
            viewport={"width": 1440, "height": 2400},
        )
        page = context.pages[0] if context.pages else await context.new_page()
        await page.goto(args.url, wait_until="domcontentloaded")
        await page.wait_for_timeout(args.wait_ms)

        title = await page.title()
        current_url = page.url
        html = await page.content()
        body_text = await page.locator("body").inner_text()

        html_path.write_text(html, encoding="utf-8")
        text_path.write_text(body_text, encoding="utf-8")
        await page.screenshot(path=str(screenshot_path), full_page=True)

        markers = await try_markers(page, output_dir)

        meta = {
            "title": title,
            "url": current_url,
            "screenshot": str(screenshot_path),
            "html": str(html_path),
            "text": str(text_path),
            "markers": markers,
        }
        meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")

        print(json.dumps(meta, ensure_ascii=False, indent=2))
        await context.close()


if __name__ == "__main__":
    asyncio.run(main())
