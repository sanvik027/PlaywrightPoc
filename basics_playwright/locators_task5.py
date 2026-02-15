""" Task 5: Validate checkout button state
Goal: Use is_enabled() to confirm form validation.
Steps:
- Add any item → go to cart → checkout.
- On the checkout info page:
- Assert Continue button is enabled (SauceDemo doesn’t disable it).
- Fill only first name → assert still enabled.
- Fill only last name → assert still enabled.
- Fill only postal code → assert still enabled.
- Fill all → click Continue → assert navigation.
This reinforces that you must check states, not assume them """


from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name","standard_user")
    page.fill("#password","secret_sauce")
    page.click("#login-button")

    page.click(".pricebar button[name='add-to-cart-sauce-labs-backpack']")
    page.click("[data-test*='shopping-cart-link']")
    continue_shopping_btn = page.locator("[data-test*='continue-shopping']")
    continue_shopping_btn.wait_for()
    assert continue_shopping_btn.is_enabled()
    page.click("button#checkout")
    page.fill("input[name='firstName']","Alekha")
    continue_btn = page.locator("input[name*='continue']")
    assert continue_btn.is_enabled()
    page.fill("input[name*='lastName']","C")
    assert continue_btn.is_enabled()
    page.fill("input[name*='postalCode']","758034")
    assert continue_btn.is_enabled()
    continue_btn.click()
    title = page.locator(".header_secondary_container span").inner_text()
    assert "Checkout" in title




