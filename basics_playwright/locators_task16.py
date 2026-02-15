"""Task 16 — Validate Sorting Functionality on SauceDemo (High Value UI Automation Task)
This task builds directly on your locator mastery and multi element handling.
You’ll automate and validate the sorting dropdown on the SauceDemo Products page.
________________________________________
Objective
Write a Playwright test that:
1.	Logs into SauceDemo
2.	Navigates to the Products page
3.	Interacts with the sorting dropdown
4.	Validates that sorting works correctly for all four options:
o	Name (A to Z)
o	Name (Z to A)
o	Price (low to high)
o	Price (high to low)
________________________________________
What You Must Validate
✔ For Name (A → Z)
•	Extract all product names
•	Verify the list is alphabetically sorted ascending
✔ For Name (Z → A)
•	Extract all product names
•	Verify the list is alphabetically sorted descending
✔ For Price (Low → High)
•	Extract all product prices
•	Convert them to numbers
•	Verify ascending order
✔ For Price (High → Low)
•	Extract all product prices
•	Convert them to numbers
•	Verify descending order """
from playwright.sync_api import sync_playwright


def login(page):
    page.goto("https://www.saucedemo.com")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    page.wait_for_load_state("networkidle")

def get_product_names(page):
    items = page.locator(".inventory_item_name")
    return [items.nth(i).text_content() for i in range(items.count())]

def get_product_prices(page):
    price = page.locator(".inventory_item_price")
    return [float(price.nth(i).text_content().replace("$",""))
                  for i in range(price.count())]

def sort_products(page, option):
    page.locator(".product_sort_container").select_option(option)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    login(page)

    # A → Z
    before = get_product_names(page)
    sort_products(page, "az")
    after = get_product_names(page)
    assert sorted(before) == after

    # Z -> A
    before = get_product_names(page)
    sort_products(page,"za")
    after = get_product_names(page)
    assert sorted(before,reverse=True) == after

    # Low-Hi
    before = get_product_prices(page)
    sort_products(page,"lohi")
    after = get_product_prices(page)
    assert sorted(before) == after

    # Hi-Low
    before = get_product_prices(page)
    sort_products(page,"hilo")
    after = get_product_prices(page)
    assert sorted(before,reverse=True) == after

