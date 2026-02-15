"""Task 11: Validate sorting Z → A
Goal:
Confirm that when the user selects Z → A from the dropdown, the UI actually sorts the product names in descending alphabetical order.
What you must do:
- Login
- Extract all product names into a list (initial list)
- Sort that list in Python using sorted(..., reverse=True)
- Apply Z → A sorting in the UI
- Extract the names again from the UI
- Assert that the UI list matches the Python‑sorted list """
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

    product_names_original = []
    product_names_af_sorting=[]
    product_names = page.locator(".inventory_item_name")
    for name in range(product_names.count()):
        product_names_original.append(product_names.nth(name).text_content())

    # change the sorting:
    dropdown = page.locator(".product_sort_container")
    # Change listing Z-A
    dropdown.select_option("za")
    product_names =page.locator(".inventory_item_name")
    for name in range(product_names.count()):
        product_names_af_sorting.append(product_names.nth(name).text_content())

    assert sorted(product_names_original,reverse=True) == product_names_af_sorting

