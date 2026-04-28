from pathlib import Path
from playwright.sync_api import sync_playwright

from config.settings import Settings
from utils.logger import get_logger
from utils.helpers import take_screenshot


log = get_logger("hooks")

REPORT_DIR = Path("reports")
SCREENSHOT_DIR = Path("screenshots")
VIDEO_DIR = REPORT_DIR / "videos"
TRACE_DIR = REPORT_DIR / "traces"

REPORT_DIR.mkdir(exist_ok=True)
SCREENSHOT_DIR.mkdir(exist_ok=True)
VIDEO_DIR.mkdir(parents=True, exist_ok=True)
TRACE_DIR.mkdir(parents=True, exist_ok=True)


def before_all(context):
    """
    Runs once before entire test suite.
    """
    context.settings = Settings(context.config.userdata)

    log.info("Starting Playwright")

    # Optimize: Start browser once for all scenarios
    context.playwright = sync_playwright().start()
    
    # Pre-launch browser for reuse
    browser_name = context.settings.browser.lower()
    if browser_name == "firefox":
        context.browser = context.playwright.firefox
    elif browser_name == "webkit":
        context.browser = context.playwright.webkit
    else:
        context.browser = context.playwright.chromium
    
    log.info(f"Browser launched: {browser_name}")

    context.browser = context.browser.launch(
        headless=context.settings.headless,
        slow_mo=context.settings.slowmo,
        # Performance optimizations (Firefox-compatible)
        args=[
            '--disable-extensions',
            '--disable-gpu'
        ]
    )

    log.info(f"Browser launched: {browser_name}")


def before_scenario(context, scenario):
    """
    Runs before each scenario.
    """
    log.info(f"Starting Scenario: {scenario.name}")

    # Optimize: Only record video/trace for failed tests
    video_dir = str(VIDEO_DIR) if context.settings.video and "failed" in scenario.name.lower() else None
    trace_enabled = context.settings.trace and "failed" in scenario.name.lower()

    context.browser_context = context.browser.new_context(
        viewport={"width": 1440, "height": 900},
        record_video_dir=video_dir,
        ignore_https_errors=True,
        # Optimize: Disable unnecessary features for speed
        java_script_enabled=False
    )

    context.page = context.browser_context.new_page()
    # Optimize: Reduce timeout for faster execution
    context.page.set_default_timeout(min(context.settings.timeout, 15000))

    if trace_enabled:
        context.browser_context.tracing.start(
            screenshots=True,
            snapshots=True,
            sources=True
        )


def after_scenario(context, scenario):
    """
    Runs after each scenario.
    """
    failed = scenario.status == "failed"

    if failed:
        log.error(f"Scenario Failed: {scenario.name}")

        if context.settings.screenshot_on_fail:
            file_name = scenario.name.replace(" ", "_")
            path = take_screenshot(context.page, file_name)
            log.info(f"Screenshot saved: {path}")

    else:
        log.info(f"Scenario Passed: {scenario.name}")

    if context.settings.trace:
        trace_name = scenario.name.replace(" ", "_") + ".zip"
        trace_path = TRACE_DIR / trace_name

        context.browser_context.tracing.stop(path=str(trace_path))
        log.info(f"Trace saved: {trace_path}")

    context.page.close()
    context.browser_context.close()


def after_all(context):
    """
    Runs once after suite completes.
    """
    log.info("Closing browser")

    context.browser.close()
    context.playwright.stop()

    log.info("Execution completed")