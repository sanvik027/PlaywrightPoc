from playwright.sync_api import sync_playwright

""""
Task 1: Verify login button state transitions
Goal: Understand is_enabled() and is_disabled().
Steps:
•	Load the login page.
•	Before typing anything, assert that the Login button is enabled.
•	Type only the username → assert Login button is still enabled.
•	Clear username → type only password → assert Login button is still enabled.
•	Type both → click Login → assert navigation.
"""

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://www.saucedemo.com/")
    login_btn_state= page.locator("[data-test = 'login-button']").is_enabled()
    assert login_btn_state == True

    username_inp = page.locator("#user-name")
    username_inp.fill("secret")
    assert login_btn_state == True

    username_inp.clear()
    password_inp = page.locator("#password")
    password_inp.fill("abcd")
    assert login_btn_state == True

    password_inp.clear()

    username_inp.fill("standard_user")
    password_inp.fill("secret_sauce")
    page.click("[data-test = 'login-button']")
    assert page.locator("span:has-text('Products')").inner_text() == "Products"



