#!/Users/TonyOpenClaw/.openclaw/venvs/playwright/bin/python
import argparse
import asyncio
from pathlib import Path

from playwright.async_api import async_playwright

LOGIN_URL = "https://micuenta.invertironline.com/ingresar?url=https://iol.invertironline.com/MiCuenta/EstadoCuenta"


async def main():
    parser = argparse.ArgumentParser(description="Open Investir Online in a persistent browser for manual login.")
    parser.add_argument("--profile-dir", default=str(Path.home() / ".openclaw" / "playwright-profile"), help="Persistent browser profile directory")
    parser.add_argument("--url", default=LOGIN_URL, help="Login URL")
    parser.add_argument("--wait-seconds", type=int, default=180, help="Time to keep the browser open for manual login")
    args = parser.parse_args()

    async with async_playwright() as p:
        context = await p.chromium.launch_persistent_context(
            user_data_dir=str(Path(args.profile_dir).expanduser().resolve()),
            headless=False,
            viewport={"width": 1440, "height": 1400},
        )
        page = context.pages[0] if context.pages else await context.new_page()
        await page.goto(args.url, wait_until="domcontentloaded")
        print("Browser opened for manual Investir Online login.")
        print(f"Profile dir: {Path(args.profile_dir).expanduser().resolve()}")
        print(f"Waiting {args.wait_seconds} seconds so you can log in manually...")
        await page.wait_for_timeout(args.wait_seconds * 1000)
        print("Closing browser. If login succeeded, session may remain stored in the persistent profile.")
        await context.close()


if __name__ == "__main__":
    asyncio.run(main())
