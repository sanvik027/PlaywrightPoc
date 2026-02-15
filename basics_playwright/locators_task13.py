"""Task 13: Validate sorting High → Low
You must:
- Login
- Extract all product prices into a list (as floats)
- Sort that list in Python using sorted(..., reverse=True)
- Apply High → Low sorting in the UI
- Extract the prices again from the UI (as floats)
- Assert that the UI list matches the Python‑sorted list"""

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
    product_prices_original = []
    product_prices_af_sorting = []
    product_price = page.locator(".inventory_item_price")

    for product in range(product_price.count()):
        num_price = float((product_price.nth(product).text_content()).replace("$",""))
        product_prices_original.append(num_price)

    # sort the price high-low
    dropdown = page.locator(".product_sort_container")
    dropdown.select_option("hilo")
    product_price = page.locator(".inventory_item_price")
    for product in range(product_price.count()):
        num_price = float((product_price.nth(product).text_content().replace("$","")))
        product_prices_af_sorting.append(num_price)

    assert sorted(product_prices_original,reverse=True) == product_prices_af_sorting




