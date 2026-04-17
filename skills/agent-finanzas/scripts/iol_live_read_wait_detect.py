#!/Users/TonyOpenClaw/.openclaw/venvs/playwright/bin/python
import argparse
import asyncio
import json
import time
from pathlib import Path

from playwright.async_api import async_playwright

LOGIN_URL = "https://micuenta.invertironline.com/ingresar?url=https://iol.invertironline.com/MiCuenta/EstadoCuenta"
ACCOUNT_URL = "https://iol.invertironline.com/MiCuenta/EstadoCuenta"
PORTFOLIO_SELECTORS = [
    "text=/Mi Portafolio/i",
    "text=/Portafolio/i",
    "a:has-text('Mi Portafolio')",
    "a:has-text('Portafolio')",
    "button:has-text('Mi Portafolio')",
    "button:has-text('Portafolio')",
]
LOGIN_MARKERS = [
    "text='Ingresa a tu cuenta'",
    "input[type='password']",
    "text=/Usuario o email/i",
]
ACCOUNT_MARKERS = [
    "text=/Estado de cuenta/i",
    "text=/Saldo total valorizado/i",
    "text=/Mi Cuenta/i",
    "text=/Portafolio/i",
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


async def save_artifacts(page, output_dir: Path, prefix: str):
    output_dir.mkdir(parents=True, exist_ok=True)
    screenshot = output_dir / f"{prefix}.png"
    html = output_dir / f"{prefix}.html"
    text = output_dir / f"{prefix}.txt"
    await page.screenshot(path=str(screenshot), full_page=True)
    html.write_text(await page.content(), encoding="utf-8")
    text.write_text(await page.locator("body").inner_text(), encoding="utf-8")
    return {
        "screenshot": str(screenshot),
        "html": str(html),
        "text": str(text),
        "title": await page.title(),
        "url": page.url,
    }


async def wait_for_account(page, timeout_seconds: int, poll_ms: int):
    deadline = time.monotonic() + timeout_seconds
    samples = []
    while time.monotonic() < deadline:
        state = await detect_state(page)
        samples.append({"state": state, "url": page.url, "title": await page.title()})
        if state == "account":
            return state, samples
        await page.wait_for_timeout(poll_ms)
    return await detect_state(page), samples


async def main():
    parser = argparse.ArgumentParser(description="Live IOL read-only session with active wait for login success.")
    parser.add_argument("--profile-dir", default=str(Path.home() / ".openclaw" / "playwright-profile"), help="Persistent browser profile directory")
    parser.add_argument("--login-url", default=LOGIN_URL, help="Login URL")
    parser.add_argument("--account-url", default=ACCOUNT_URL, help="Account URL after login")
    parser.add_argument("--timeout-seconds", type=int, default=420, help="Maximum time to wait for successful login")
    parser.add_argument("--poll-ms", type=int, default=3000, help="Polling interval while waiting for account detection")
    parser.add_argument("--post-login-wait-ms", type=int, default=8000, help="Wait after login validation")
    parser.add_argument("--output-dir", default=str(Path.home() / ".openclaw" / "browser-captures" / "investironline" / "live-read-wait-detect"), help="Directory for artifacts")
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
        print("Manual login window opened for IOL.")
        print(f"Waiting up to {args.timeout_seconds} seconds for successful login detection...")

        state, samples = await wait_for_account(page, args.timeout_seconds, args.poll_ms)

        if state != "account":
            try:
                await page.goto(args.account_url, wait_until="domcontentloaded")
                await page.wait_for_timeout(args.post_login_wait_ms)
                state = await detect_state(page)
            except Exception:
                pass

        account_artifacts = await save_artifacts(page, output_dir, "estado_cuenta")

        clicked_selector = None
        portfolio_artifacts = None
        navigation_errors = []
        if state == "account":
            for sel in PORTFOLIO_SELECTORS:
                try:
                    loc = page.locator(sel).first
                    if await loc.count() > 0:
                        await loc.scroll_into_view_if_needed(timeout=3000)
                        await loc.click(timeout=5000)
                        await page.wait_for_timeout(args.post_login_wait_ms)
                        clicked_selector = sel
                        portfolio_artifacts = await save_artifacts(page, output_dir, "portafolio")
                        break
                except Exception as exc:
                    navigation_errors.append({"selector": sel, "error": str(exc)})

        result = {
            "state": state,
            "account": account_artifacts,
            "portfolio": portfolio_artifacts,
            "clicked_selector": clicked_selector,
            "navigation_errors": navigation_errors,
            "samples": samples[-10:],
        }
        result_path = output_dir / "session_result.json"
        result_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        print(json.dumps(result, ensure_ascii=False, indent=2))

        print("Closing browser.")
        await context.close()


if __name__ == "__main__":
    asyncio.run(main())
