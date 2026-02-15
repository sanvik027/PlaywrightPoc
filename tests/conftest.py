import pytest
from utils.playwright_factory import PlaywrightFactory

@pytest.fixture(scope="function")
def setup():
    factory = PlaywrightFactory()
    playwright, browser, context, page = factory.launch_browser()

    yield page

    context.close()
    browser.close()
    playwright.stop()

