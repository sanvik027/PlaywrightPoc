from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://www.saucedemo.com")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")

    add_cart_btn=page.locator("[data-test$='add-to-cart-sauce-labs-backpack']")
    assert add_cart_btn.is_visible() == True
    assert add_cart_btn.is_enabled() == True
    add_cart_btn.click()

    remove_btn= page.locator("[data-test$='remove-sauce-labs-backpack']")
    remove_btn.wait_for()
    assert add_cart_btn.is_hidden() == True

    assert remove_btn.is_visible() == True
    assert remove_btn.is_enabled() == True
