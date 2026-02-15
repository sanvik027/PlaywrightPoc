import time
import os
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from utils.logger import Logger


class BasePage:

    def __init__(self, page):
        self.page = page
        self.log = Logger.get_logger(self.__class__.__name__)

    # Highlight element for debugging
    def highlight(self, locator):
        try:
            script = "el => el.style.border='3px solid red'"
            self.page.eval_on_selector(locator, script)
        except Exception:
            pass

    # Generic retry wrapper
    def retry(self, func, retries=3, delay=1):
        for attempt in range(retries):
            try:
                return func()
            except PlaywrightTimeoutError as e:
                self.log.warning(f"Timeout on attempt {attempt+1}: {e}")
            except Exception as e:
                self.log.warning(f"Retry {attempt+1}/{retries} failed: {e}")
            time.sleep(delay)
        raise Exception(f"Action failed after {retries} retries")

    # Click wrapper
    def click(self, locator, timeout=5000):
        self.log.info(f"Clicking: {locator}")
        self.highlight(locator)

        def action():
            return self.page.locator(locator).click(timeout=timeout)

        return self.retry(action)

    # Fill wrapper
    def fill(self, locator, value, timeout=5000):
        self.log.info(f"Filling '{value}' into: {locator}")
        self.highlight(locator)

        def action():
            return self.page.locator(locator).fill(value, timeout=timeout)

        return self.retry(action)

    # Get text
    def get_text(self, locator, timeout=5000):
        self.log.info(f"Getting text from: {locator}")

        def action():
            return self.page.locator(locator).inner_text(timeout=timeout)

        return self.retry(action)

    # Assertion wrapper
    def assert_text(self, locator, expected, timeout=5000):
        self.log.info(f"Asserting text '{expected}' in: {locator}")

        try:
            self.page.locator(locator).wait_for(timeout=timeout)
            actual = self.get_text(locator)
            assert expected in actual, f"Expected '{expected}', got '{actual}'"
        except PlaywrightTimeoutError:
            self.log.error(f"Element not found: {locator}")
            raise

    # Screenshot utility
    def screenshot(self, name='failure'):
        folder = "reports/screenshots"
        os.makedirs(folder, exist_ok=True)

        path = f"{folder}/{name}_{int(time.time())}.png"
        self.page.screenshot(path=path)
        self.log.info(f"Screenshot saved: {path}")