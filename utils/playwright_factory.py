import yaml
from playwright.sync_api import sync_playwright

class PlaywrightFactory:

    def __init__(self, config_path ="C:\Playwright_poc\configs\config.yaml"):
        with open(config_path) as file:
            self.config = yaml.safe_load(file)

    def launch_browser(self):
        playwright = sync_playwright().start()
        browser_type = self.config["browser"]
        headless = self.config["headless"]
        slow_mo =self.config["slow_mo"]

        browser = getattr(playwright, browser_type).launch(
            headless=headless,slow_mo=slow_mo)

        context = browser.new_context(
            viewport=self.config["viewport"],
            record_video_dir ="reports/videos" if self.config["video"] else None

        )

        page = context.new_page()
        return playwright,browser,context,page




