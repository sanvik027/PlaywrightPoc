"""Task 14: Extract details of “Sauce Labs Backpack”
You must:
- Login
- Locate the product container for “Sauce Labs Backpack”
- From that container, extract:
- Product name
- Product description
- Product price
- Print all three values
- Assert that the name is exactly “Sauce Labs Backpack”"""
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

    # Filter the product container
    product = page.locator(".inventory_item").filter(has_text='Sauce Labs Backpack')
    # Extract details from inside the container
    name = product.locator(".inventory_item_name").text_content()
    desc = product.locator(".inventory_item_desc").text_content()
    price = product.locator(".inventory_item_price").text_content()

    # Print values
    print("Name:", name)
    print("Description:", desc)
    print("Price:", price)

    # Assertion
    assert name == "Sauce Labs Backpack"




