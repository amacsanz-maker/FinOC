#!/Users/TonyOpenClaw/.openclaw/venvs/playwright/bin/python
import argparse
import asyncio
import json
import time
from pathlib import Path

from playwright.async_api import async_playwright

X_HOME = "https://x.com/home"
X_LOGIN = "https://x.com/i/flow/login"

LOGIN_HINTS = [
    "text=/sign in/i",
    "text=/inicia sesión/i",
    "input[autocomplete='username']",
    "input[name='text']",
    "input[type='password']",
]
ACCOUNT_HINTS = [
    "a[aria-label='Profile']",
    "a[href='/home']",
    "[data-testid='SideNav_NewTweet_Button']",
    "[data-testid='AppTabBar_Home_Link']",
    "text=/For you/i",
    "text=/Para ti/i",
]


async def detect_state(page):
    for sel in ACCOUNT_HINTS:
        try:
            if await page.locator(sel).count() > 0:
                return "account"
        except Exception:
            pass
    for sel in LOGIN_HINTS:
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
    try:
        body_text = await page.locator("body").inner_text()
    except Exception:
        body_text = ""
    text.write_text(body_text, encoding="utf-8")
    return {
        "title": await page.title(),
        "url": page.url,
        "screenshot": str(screenshot),
        "html": str(html),
        "text": str(text),
    }


async def wait_for_login(page, timeout_seconds: int, poll_ms: int):
    deadline = time.monotonic() + timeout_seconds
    samples = []
    while time.monotonic() < deadline:
        state = await detect_state(page)
        samples.append({"state": state, "url": page.url, "title": await page.title()})
        if state == "account":
            return True, samples
        await page.wait_for_timeout(poll_ms)
    return False, samples


async def main():
    parser = argparse.ArgumentParser(description="Manual login verifier for X with persistent Playwright profile.")
    parser.add_argument("--profile-dir", default=str(Path.home() / ".openclaw" / "playwright-x-profile"), help="Persistent browser profile directory")
    parser.add_argument("--output-dir", default=str(Path.home() / ".openclaw" / "browser-captures" / "x" / "manual-login-verify"), help="Directory for artifacts")
    parser.add_argument("--timeout-seconds", type=int, default=420, help="Max time to wait for manual login")
    parser.add_argument("--poll-ms", type=int, default=3000, help="Polling interval")
    args = parser.parse_args()

    output_dir = Path(args.output_dir).expanduser().resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    async with async_playwright() as p:
        context = await p.chromium.launch_persistent_context(
            user_data_dir=str(Path(args.profile_dir).expanduser().resolve()),
            headless=False,
            viewport={"width": 1440, "height": 1200},
        )
        page = context.pages[0] if context.pages else await context.new_page()

        await page.goto(X_LOGIN, wait_until="domcontentloaded")
        print("X login window opened. Complete login manually.")
        ok, samples = await wait_for_login(page, args.timeout_seconds, args.poll_ms)
        if ok:
            try:
                await page.goto(X_HOME, wait_until="domcontentloaded")
                await page.wait_for_timeout(3000)
            except Exception:
                pass
        artifacts = await capture(page, output_dir, "verify")
        result = {
            "ok": ok,
            "state": await detect_state(page),
            "samples": samples[-12:],
            **artifacts,
        }
        result_path = output_dir / "result.json"
        result_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        print(json.dumps(result, ensure_ascii=False, indent=2))
        print("Closing browser.")
        await context.close()


if __name__ == "__main__":
    asyncio.run(main())
