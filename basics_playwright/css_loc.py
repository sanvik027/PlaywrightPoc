from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://www.saucedemo.com")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")

    #Select the second product’s price using CSS only.
    second_product_price = page.locator(".inventory_item:nth-child(2) .pricebar .inventory_item_price").inner_text()
    assert "$9.99" in second_product_price

    #Select the third product’s Add to Cart button using CSS only.
    page.click(".inventory_item:nth-child(3) button")

    # Select the description of the 4th product.
    fourth_product_description = page.locator(".inventory_item:nth-child(4) .inventory_item_desc").inner_text()
    assert "quarter-zip" in fourth_product_description

    # Select the product image inside each product card.
    page.locator(".inventory_item  .inventory_item_img").highlight()
    # .inventory_item  img.inventory_item_img