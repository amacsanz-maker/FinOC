#!/Users/TonyOpenClaw/.openclaw/venvs/playwright/bin/python
import argparse
import asyncio
import json
import time
from pathlib import Path

from playwright.async_api import async_playwright

LOGIN_URL = "https://micuenta.invertironline.com/ingresar?url=https://iol.invertironline.com/MiCuenta/EstadoCuenta"
ACCOUNT_MARKERS = [
    "text=/Estado de cuenta/i",
    "text=/Saldo total valorizado/i",
    "text=/Mi Cuenta/i",
    "text=/Mi Portafolio/i",
]
LOGIN_MARKERS = [
    "text='Ingresa a tu cuenta'",
    "input[type='password']",
    "text=/Usuario o email/i",
]
PORTFOLIO_SELECTORS = [
    "#btn-ec-ver-portafolio",
    "text=/Mi Portafolio/i",
    "a:has-text('Mi Portafolio')",
    "text=/Portafolio/i",
]
READY_HINTS = [
    "mi portafolio",
    "tenencias",
    "rendimiento",
    "resultado",
    "valuación",
    "cantidad",
    "acciones",
    "bonos",
    "cedears",
    "fci",
    "obligaciones negociables",
]
BLOCKING_HINTS = [
    "calculando...",
    "cargando",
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


async def capture(page, output_dir: Path, prefix: str):
    output_dir.mkdir(parents=True, exist_ok=True)
    screenshot = output_dir / f"{prefix}.png"
    html = output_dir / f"{prefix}.html"
    text = output_dir / f"{prefix}.txt"
    await page.screenshot(path=str(screenshot), full_page=True)
    html.write_text(await page.content(), encoding="utf-8")
    body_text = await page.locator("body").inner_text()
    text.write_text(body_text, encoding="utf-8")
    return {
        "title": await page.title(),
        "url": page.url,
        "screenshot": str(screenshot),
        "html": str(html),
        "text": str(text),
        "body_text": body_text,
    }


async def wait_for_account(page, timeout_seconds: int, poll_ms: int):
    deadline = time.monotonic() + timeout_seconds
    samples = []
    while time.monotonic() < deadline:
        state = await detect_state(page)
        samples.append({"state": state, "url": page.url, "title": await page.title()})
        if state == "account":
            return True, samples
        await page.wait_for_timeout(poll_ms)
    return False, samples


async def wait_for_portfolio_ready(page, timeout_seconds: int, poll_ms: int):
    deadline = time.monotonic() + timeout_seconds
    samples = []
    while time.monotonic() < deadline:
        body_text = (await page.locator("body").inner_text()).lower()
        ready_hits = [hint for hint in READY_HINTS if hint in body_text]
        blocking_hits = [hint for hint in BLOCKING_HINTS if hint in body_text]
        state = await detect_state(page)
        sample = {
            "state": state,
            "url": page.url,
            "title": await page.title(),
            "ready_hits": ready_hits,
            "blocking_hits": blocking_hits,
        }
        samples.append(sample)
        if state == "account" and ready_hits and not blocking_hits and "miportafolio" in page.url.lower():
            return True, samples
        await page.wait_for_timeout(poll_ms)
    return False, samples


async def main():
    parser = argparse.ArgumentParser(description="IOL portfolio read via in-app click with slow-load tolerance.")
    parser.add_argument("--profile-dir", default=str(Path.home() / ".openclaw" / "playwright-profile"), help="Persistent browser profile directory")
    parser.add_argument("--login-url", default=LOGIN_URL, help="Login URL")
    parser.add_argument("--login-timeout-seconds", type=int, default=420, help="Maximum time to wait for successful login")
    parser.add_argument("--portfolio-timeout-seconds", type=int, default=240, help="Maximum time to wait for portfolio content")
    parser.add_argument("--poll-ms", type=int, default=3000, help="Polling interval")
    parser.add_argument("--output-dir", default=str(Path.home() / ".openclaw" / "browser-captures" / "investironline" / "portfolio-via-click-slow"), help="Directory for artifacts")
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
        print(f"Waiting up to {args.login_timeout_seconds} seconds for account detection...")

        account_ok, account_samples = await wait_for_account(page, args.login_timeout_seconds, args.poll_ms)
        account_artifacts = await capture(page, output_dir, "estado_cuenta")

        clicked_selector = None
        click_errors = []
        portfolio_ok = False
        portfolio_samples = []
        portfolio_artifacts = None

        if account_ok:
            for sel in PORTFOLIO_SELECTORS:
                try:
                    loc = page.locator(sel).first
                    if await loc.count() > 0:
                        await loc.scroll_into_view_if_needed(timeout=5000)
                        await loc.click(timeout=7000)
                        clicked_selector = sel
                        break
                except Exception as exc:
                    click_errors.append({"selector": sel, "error": str(exc)})

            portfolio_ok, portfolio_samples = await wait_for_portfolio_ready(page, args.portfolio_timeout_seconds, args.poll_ms)
            portfolio_artifacts = await capture(page, output_dir, "portafolio")

        result = {
            "account_ok": account_ok,
            "clicked_selector": clicked_selector,
            "click_errors": click_errors,
            "portfolio_ok": portfolio_ok,
            "account": {k: v for k, v in account_artifacts.items() if k != "body_text"},
            "portfolio": {k: v for k, v in portfolio_artifacts.items() if k != "body_text"} if portfolio_artifacts else None,
            "account_samples": account_samples[-10:],
            "portfolio_samples": portfolio_samples[-12:],
        }
        result_path = output_dir / "result.json"
        result_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        print(json.dumps(result, ensure_ascii=False, indent=2))

        print("Closing browser.")
        await context.close()


if __name__ == "__main__":
    asyncio.run(main())
