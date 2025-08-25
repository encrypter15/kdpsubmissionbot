# utils/browser.py
# Developer: Encrypter15 (encrypter15@gmail.com)
# License: MIT
# Description: Initializes and manages Playwright browser instances for KDP automation.
# Version: 1.0.0
# Recent Changes:
# - 1.0.0 (2025-08-25): Initial implementation with Playwright Chromium browser launch and context setup.
# - 1.0.1 (2025-08-26): Planned - Add support for browser context persistence to handle sessions across multiple books.
# - 1.0.2 (2025-08-27): Planned - Add browser configuration options (e.g., proxy support).

from playwright.sync_api import sync_playwright

def launch_browser(headless=True):
    """
    Launches a Playwright Chromium browser instance.
    
    Args:
        headless: Whether to run in headless mode (default: True).
    
    Returns:
        Tuple of (browser, context, page) for automation.
    """
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=headless)
    context = browser.new_context()
    page = context.new_page()
    return browser, context, page
