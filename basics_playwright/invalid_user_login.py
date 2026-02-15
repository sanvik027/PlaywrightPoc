from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.firefox.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    # TC01 Invalid user login
    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name", "user")
    page.fill("#password", "password")
    page.click("#login-button")
    page.locator("h3[data-test='error']").wait_for()
    error_message = page.locator("h3[data-test='error']").inner_text()
    assert "do not match any user" in error_message, "Error message mismatch"
    print("Invalid_user_Login test passed!")
    context.close()
    browser.close()


