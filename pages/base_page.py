from playwright.sync_api import expect
from utils.logger import get_logger


class BasePage:
    """
    Parent class for all pages.
    Shared browser actions + assertions.
    """

    def __init__(self, page):
        self.page = page
        self.log = get_logger(self.__class__.__name__)

    # ---------------------------------
    # Navigation
    # ---------------------------------

    def open(self, url):
        self.log.info(f"Opening URL: {url}")
        try:
            self.page.goto(url, timeout=30000)  # Increased timeout
            self.wait_for_load_state()
        except Exception as e:
            self.log.warning(f"Page navigation timeout, retrying: {e}")
            # Retry once
            self.page.goto(url, timeout=30000)
            self.wait_for_load_state()

    def refresh(self):
        self.log.info("Refreshing page")
        self.page.reload()

    def current_url(self):
        return self.page.url

    # ---------------------------------
    # Locators
    # ---------------------------------

    def locator(self, selector):
        return self.page.locator(selector)

    # ---------------------------------
    # Actions
    # ---------------------------------

    def click(self, locator):
        self.log.info("Click action")
        locator.wait_for(state="visible")
        locator.click()

    def fill(self, locator, value):
        self.log.info(f"Fill input: {value}")
        locator.wait_for(state="visible")
        locator.fill("")
        locator.fill(value)

    def type(self, locator, value, delay=50):
        self.log.info(f"Typing value: {value}")
        locator.wait_for(state="visible")
        locator.fill("")
        locator.type(value, delay=delay)

    def hover(self, locator):
        locator.wait_for(state="visible")
        locator.hover()

    def double_click(self, locator):
        locator.wait_for(state="visible")
        locator.dblclick()

    def press(self, locator, key):
        locator.wait_for(state="visible")
        locator.press(key)

    # ---------------------------------
    # Waits
    # ---------------------------------

    def wait_visible(self, locator):
        expect(locator).to_be_visible()

    def wait_hidden(self, locator):
        expect(locator).not_to_be_visible()

    def wait_text(self, locator, text):
        expect(locator).to_contain_text(text)

    def wait_page_ready(self):
        self.page.wait_for_load_state("domcontentloaded")
        self.page.wait_for_load_state("networkidle")

    # ---------------------------------
    # Assertions
    # ---------------------------------

    def should_be_visible(self, locator):
        expect(locator).to_be_visible()

    def should_have_text(self, locator, text):
        expect(locator).to_have_text(text)

    def should_contain_text(self, locator, text):
        expect(locator).to_contain_text(text)

    def should_have_count(self, locator, count):
        expect(locator).to_have_count(count)

    # ---------------------------------
    # Utilities
    # ---------------------------------

    def get_text(self, locator):
        locator.wait_for(state="visible")
        return locator.inner_text().strip()

    def get_all_texts(self, locator):
        return locator.all_inner_texts()

    def is_visible(self, locator):
        return locator.is_visible()

    def screenshot(self, file_path):
        self.page.screenshot(path=file_path, full_page=True)

    def select_dropdown_text(self, locator, text):
        locator.select_option(label=text)

    def scroll_into_view(self, locator):
        locator.scroll_into_view_if_needed()
    
    def navigate_to(self, url):
        """Navigate to specific URL"""
        self.open(url)
    
    def wait_for_load_state(self, state="domcontentloaded"):
        """Wait for page load state"""
        self.page.wait_for_load_state(state)