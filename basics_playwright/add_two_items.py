from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    # TC02 - Add two items to cart
    # TC03 - Remove an item from cart
    # TC04 - Sort products (A→Z, Z→A)- pending as don't know how to handle dropdown
    # TC05- Navigate to product details page
    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name","standard_user")
    page.fill("#password","secret_sauce")
    page.click("#login-button")
    assert "inventory" in page.url

    # Add item1 to cart
    page.click("#add-to-cart-sauce-labs-backpack")
    # Add item2 to cart
    page.click("#add-to-cart-sauce-labs-bike-light")

    assert page.locator(".shopping_cart_badge").inner_text() =="2"
    # Remove an item from the cart
    page.click("#remove-sauce-labs-bike-light")
    assert page.locator(".shopping_cart_badge").inner_text() == "1"
    # Sort product A-Z to Z-A

    # navigate to the product details page
    page.click("//a[.='Sauce Labs Backpack']")
    page.locator("#back-to-products").wait_for()
    back_btn = page.locator("#back-to-products").inner_text()
    assert "Back" in back_btn

    context.close()
    browser.close()