import time
from pathlib import Path
from playwright.sync_api import expect, TimeoutError


SCREENSHOT_DIR = Path("screenshots")
SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)


def wait_visible(locator, timeout=10000):
    """
    Wait until locator is visible.
    """
    expect(locator).to_be_visible(timeout=timeout)


def wait_hidden(locator, timeout=10000):
    """
    Wait until locator disappears.
    """
    expect(locator).not_to_be_visible(timeout=timeout)


def safe_click(locator, timeout=10000):
    """
    Wait and click.
    """
    wait_visible(locator, timeout)
    locator.click()


def safe_fill(locator, value, timeout=10000):
    """
    Wait, clear and fill input.
    """
    wait_visible(locator, timeout)
    locator.fill("")
    locator.fill(value)


def safe_type(locator, value, delay=80, timeout=10000):
    """
    Type slowly for flaky fields.
    """
    wait_visible(locator, timeout)
    locator.fill("")
    locator.type(value, delay=delay)


def get_text(locator, timeout=10000):
    """
    Return trimmed text.
    """
    wait_visible(locator, timeout)
    return locator.inner_text().strip()


def assert_text(locator, expected, timeout=10000):
    """
    Exact text validation.
    """
    expect(locator).to_have_text(expected, timeout=timeout)


def assert_contains(locator, expected, timeout=10000):
    """
    Partial text validation.
    """
    expect(locator).to_contain_text(expected, timeout=timeout)


def wait_seconds(seconds):
    """
    Explicit pause only if needed.
    """
    time.sleep(seconds)


def take_screenshot(page, name="failure"):
    """
    Capture screenshot with timestamp.
    """
    file_name = f"{int(time.time())}_{name}.png"
    path = SCREENSHOT_DIR / file_name
    page.screenshot(path=str(path), full_page=True)
    return str(path)


def retry_click(locator, retries=3, timeout=5000):
    """
    Retry click for unstable UI.
    """
    last_error = None

    for _ in range(retries):
        try:
            safe_click(locator, timeout)
            return
        except Exception as exc:
            last_error = exc
            time.sleep(1)

    raise last_error


def wait_page_loaded(page):
    """
    Wait for DOM and network.
    """
    page.wait_for_load_state("domcontentloaded")
    page.wait_for_load_state("networkidle")