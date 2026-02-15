from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name","standard_user")
    page.fill("#password","secret_sauce")
    page.click("#login-button")

    assert "inventory" in page.url
    print("Login  Successful")

    print(page.title())
    browser.close()