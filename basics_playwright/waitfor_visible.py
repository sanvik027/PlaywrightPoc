from playwright.sync_api import sync_playwright

""" Task 2: Wait for error message and assert visibility
Goal: Practice wait_for() + is_visible().
Steps:
•	Try invalid login.
•	Wait for the error message.
•	Assert: 
o	it is visible
o	it contains the correct text
o	the error icon is visible
o	the close button is enabled
This builds confidence in waiting for UI feedback. """

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://www.saucedemo.com/")
    page.fill("input[name='user-name']", "sauce")
    page.fill('#password', '123')
    page.click("#login-button")
    error_loc = page.locator("h3[data-test='error']:has-text('Epic sadface: Username and password do not match any user in this service')")
    error_loc.wait_for()
    # error icon inside the container
    assert page.locator("h3[data-test='error'] svg").is_visible()

    assert error_loc.is_visible()
    assert "Username and password do not match any user" in error_loc.inner_text()
    assert page.locator("[data-test='error-button']").is_visible()


