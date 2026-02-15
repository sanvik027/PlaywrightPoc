"""
Task 9: Extract all product prices
Goal: Work with collections and convert extracted text into usable numeric values.
What you must do:
•	Login
•	Locate all product price elements
•	Loop through them
•	Extract the price text (like $29.99)
•	Convert it into a float (like 29.99)
•	Assert there are exactly 6 prices
•	Assert all prices are greater than 0
•	Print the final list of numeric price
"""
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
    products_price = page.locator(".inventory_item_price")
    count = products_price.count()
    assert count == 6
    numeric_prices = []  # list to store converted prices

    for i in range(count):
        product_price = products_price.nth(i).text_content()
        fProduct_price = product_price.replace("$", "")
        numeric_prices.append(float(fProduct_price))
    print(numeric_prices)
    browser.close()



