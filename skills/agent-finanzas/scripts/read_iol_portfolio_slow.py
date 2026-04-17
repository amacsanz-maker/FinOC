#!/Users/TonyOpenClaw/.openclaw/venvs/playwright/bin/python
import argparse
import asyncio
import json
import time
from pathlib import Path

from playwright.async_api import async_playwright

LOGIN_URL = "https://micuenta.invertironline.com/ingresar?url=https://iol.invertironline.com/MiCuenta/EstadoCuenta"
PORTFOLIO_URL = "https://iol.invertironline.com/MiCuenta/MiPortafolio"
LOGIN_MARKERS = [
    "text='Ingresa a tu cuenta'",
    "input[type='password']",
    "text=/Usuario o email/i",
]
READY_HINTS = [
    "mi portafolio",
    "tenencias",
    "rendimiento",
    "resultado",
    "valuación",
    "cantidad",
    "bonos",
    "acciones",
    "cedears",
    "fci",
    "obligaciones negociables",
]
BLOCKING_HINTS = [
    "calculando...",
    "cargando",
]


async def is_login(page):
    for sel in LOGIN_MARKERS:
        try:
            if await page.locator(sel).count() > 0:
                return True
        except Exception:
            pass
    return False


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
        "screenshot": str(screenshot),
        "html": str(html),
        "text": str(text),
        "title": await page.title(),
        "url": page.url,
        "body_text": body_text,
    }


async def wait_for_portfolio_data(page, timeout_seconds: int, poll_ms: int):
    deadline = time.monotonic() + timeout_seconds
    samples = []
    while time.monotonic() < deadline:
        body_text = (await page.locator("body").inner_text()).lower()
        ready_hits = [hint for hint in READY_HINTS if hint in body_text]
        blocking_hits = [hint for hint in BLOCKING_HINTS if hint in body_text]
        sample = {
            "url": page.url,
            "title": await page.title(),
            "ready_hits": ready_hits,
            "blocking_hits": blocking_hits,
            "is_login": await is_login(page),
        }
        samples.append(sample)
        if not sample["is_login"] and ready_hits and not blocking_hits:
            return True, samples
        await page.wait_for_timeout(poll_ms)
        try:
            await page.reload(wait_until="domcontentloaded")
        except Exception:
            pass
        await page.wait_for_timeout(2000)
    return False, samples


async def main():
    parser = argparse.ArgumentParser(description="Read IOL portfolio with slow-load tolerance and manual login.")
    parser.add_argument("--profile-dir", default=str(Path.home() / ".openclaw" / "playwright-profile"), help="Persistent browser profile directory")
    parser.add_argument("--login-url", default=LOGIN_URL, help="Login URL")
    parser.add_argument("--portfolio-url", default=PORTFOLIO_URL, help="Portfolio URL")
    parser.add_argument("--login-wait-seconds", type=int, default=420, help="Time available for manual login")
    parser.add_argument("--portfolio-timeout-seconds", type=int, default=240, help="Max time to wait for portfolio data")
    parser.add_argument("--poll-ms", type=int, default=7000, help="Polling interval while waiting for portfolio data")
    parser.add_argument("--output-dir", default=str(Path.home() / ".openclaw" / "browser-captures" / "investironline" / "portfolio-slow-read"), help="Directory for artifacts")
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
        print(f"You have {args.login_wait_seconds} seconds to complete login.")
        await page.wait_for_timeout(args.login_wait_seconds * 1000)

        await page.goto(args.portfolio_url, wait_until="domcontentloaded")
        ok, samples = await wait_for_portfolio_data(page, args.portfolio_timeout_seconds, args.poll_ms)
        artifacts = await capture(page, output_dir, "portafolio_slow")

        result = {
            "ok": ok,
            "title": artifacts["title"],
            "url": artifacts["url"],
            "screenshot": artifacts["screenshot"],
            "html": artifacts["html"],
            "text": artifacts["text"],
            "samples": samples[-12:],
        }
        result_path = output_dir / "portfolio_slow_result.json"
        result_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        print(json.dumps(result, ensure_ascii=False, indent=2))

        print("Closing browser.")
        await context.close()


if __name__ == "__main__":
    asyncio.run(main())
