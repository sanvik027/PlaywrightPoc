"""Task 10: Validate sorting A → Z
Goal: Compare UI sorting with Python sorting.
What you must do:
•	Login
•	Extract all product names into a list
•	Sort that list in Python
•	Apply A → Z sorting in the UI
•	Extract the names again
•	Assert both lists match """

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

    product_names = []
    product_names_sorted =[]
    product_name = page.locator(".inventory_item_name ")
    for name in range(product_name.count()):
        product_names.append(product_name.nth(name).text_content())


    dropdown = page.locator(".product_sort_container")
    # Select A-Z
    dropdown.select_option("az")
    product_name_drp = page.locator(".inventory_item_name ")
    for dname in range(product_name_drp.count()):
        product_names_sorted.append(product_name_drp.nth(dname).text_content())
    assert sorted(product_names) == product_names_sorted



