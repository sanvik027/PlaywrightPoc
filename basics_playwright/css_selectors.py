from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://www.saucedemo.com")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")

    # Select all Add to Cart buttons using only a starts‑with selecto
    """add_card_btn = page.locator("[data-test^='add-to-cart']")
    while add_card_btn.count() > 0:
        add_card_btn.first.click()


    assert "6" in page.locator("[data-test$='badge']").inner_text()"""

    # Select all product images using an ends‑with selector ($=).
    page.locator("[data-test$='img']").highlight()

    # Select the Add to Cart button for “Sauce Labs Fleece Jacket” using a contains selector (*=).
    page.locator("[data-test*='fleece'][name*='fleece']").click()
    assert "1" in page.locator("[data-test$='badge']").inner_text()

    # Select all buttons except Remove buttons using the :not() selector.
    buttons = page.locator("button:not([data-test^='remove'])")
    print(buttons.count())

