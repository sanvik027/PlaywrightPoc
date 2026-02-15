""" Task 8: Extract all product names
Goal: Learn how to extract text from a list of elements.
Steps:
1.	Login
2.	Locate all product name elements
3.	Loop through them
4.	Print each name
5.	Assert that there are exactly 6 names
6.	Assert that none of them are empty
This teaches you:
•	how to work with collections
•	how to extract text
•	how to validate list size
•	how to ensure data integrity """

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

    proudcts_names = page.locator(".inventory_item_name ")
    count = proudcts_names.count()
    assert count == 6
    for i in range(count):
        product = proudcts_names.nth(i).inner_text()
        print(product)
        assert product !=""