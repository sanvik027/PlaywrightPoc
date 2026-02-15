from playwright.sync_api import Page
from utils.locator_reader import LocatorReader

class LoginPage:

    def __init__(self, page: Page):
        self.page = page

    def user_name_input(self):
        return self.page.locator(LocatorReader.get_locator("login_page","username_input"))

    def password_input(self):
        return self.page.locator(LocatorReader.get_locator("login_page","password_input"))

    def login_button(self):
        return self.page.locator(LocatorReader.get_locator("login_page","login_button"))

    def error_message(self):
        return self.page.locator(LocatorReader.get_locator("login_page","error_message"))








