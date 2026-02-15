""" Task 15: Validate the price of “Sauce Labs Bike Light”
This is a small but powerful exercise that reinforces the filtering pattern.
You must:
•	Login
•	Filter the product container for “Sauce Labs Bike Light”
•	Extract its price
•	Assert that the price is $9.99
This is the simplest version of a real world “validate product details” test. """
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.saucedemo.com")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    page.wait_for_load_state("networkidle")
    assert "Products" in page.locator("span.title:has-text('Products')").inner_text()

    # •	Filter the product container for “Sauce Labs Bike Light”
    product = page.locator(".inventory_item").filter(has_text='Sauce Labs Bike Light')
    product.wait_for()
    # •	Extract its price
    price = product.locator(".inventory_item_price").text_content()
    #•	Assert that the price is $9.99
    assert "9.99" in price


