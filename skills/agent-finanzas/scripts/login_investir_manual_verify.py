#!/Users/TonyOpenClaw/.openclaw/venvs/playwright/bin/python
import argparse
import asyncio
import json
from pathlib import Path

from playwright.async_api import async_playwright

LOGIN_URL = "https://micuenta.invertironline.com/ingresar?url=https://iol.invertironline.com/MiCuenta/EstadoCuenta"
TARGET_URL = "https://iol.invertironline.com/MiCuenta/EstadoCuenta"

LOGIN_MARKERS = [
    "text='Ingresa a tu cuenta'",
    "input[type='password']",
    "text=/Usuario o email/i",
]

ACCOUNT_MARKERS = [
    "text=/Estado de Cuenta/i",
    "text=/Mi Cuenta/i",
    "text=/Portfolio/i",
    "text=/Saldo/i",
    "text=/Tenencias/i",
]


async def detect_state(page):
    for sel in ACCOUNT_MARKERS:
        try:
            if await page.locator(sel).count() > 0:
                return "account"
        except Exception:
            pass
    for sel in LOGIN_MARKERS:
        try:
            if await page.locator(sel).count() > 0:
                return "login"
        except Exception:
            pass
    return "unknown"


async def main():
    parser = argparse.ArgumentParser(description="Open Investir Online for manual login and verify resulting session state.")
    parser.add_argument("--profile-dir", default=str(Path.home() / ".openclaw" / "playwright-profile"), help="Persistent browser profile directory")
    parser.add_argument("--login-url", default=LOGIN_URL, help="Login URL")
    parser.add_argument("--target-url", default=TARGET_URL, help="Account URL to validate after login")
    parser.add_argument("--wait-seconds", type=int, default=300, help="Time to keep browser open for manual login")
    parser.add_argument("--output-dir", default=str(Path.home() / ".openclaw" / "browser-captures" / "investironline" / "manual-login-verify"), help="Directory for verification artifacts")
    args = parser.parse_args()

    output_dir = Path(args.output_dir).expanduser().resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    async with async_playwright() as p:
        context = await p.chromium.launch_persistent_context(
            user_data_dir=str(Path(args.profile_dir).expanduser().resolve()),
            headless=False,
            viewport={"width": 1440, "height": 1400},
        )
        page = context.pages[0] if context.pages else await context.new_page()
        await page.goto(args.login_url, wait_until="domcontentloaded")
        print("Browser opened for manual Investir Online login.")
        print(f"Profile dir: {Path(args.profile_dir).expanduser().resolve()}")
        print(f"Waiting {args.wait_seconds} seconds so you can log in manually...")
        await page.wait_for_timeout(args.wait_seconds * 1000)

        await page.goto(args.target_url, wait_until="domcontentloaded")
        await page.wait_for_timeout(8000)

        state = await detect_state(page)
        title = await page.title()
        current_url = page.url
        body_text = await page.locator("body").inner_text()

        screenshot_path = output_dir / "verify.png"
        html_path = output_dir / "verify.html"
        text_path = output_dir / "verify.txt"
        json_path = output_dir / "verify.json"

        await page.screenshot(path=str(screenshot_path), full_page=True)
        html_path.write_text(await page.content(), encoding="utf-8")
        text_path.write_text(body_text, encoding="utf-8")

        result = {
            "state": state,
            "title": title,
            "url": current_url,
            "screenshot": str(screenshot_path),
            "html": str(html_path),
            "text": str(text_path),
        }
        json_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        print(json.dumps(result, ensure_ascii=False, indent=2))

        print("Closing browser.")
        await context.close()


if __name__ == "__main__":
    asyncio.run(main())
