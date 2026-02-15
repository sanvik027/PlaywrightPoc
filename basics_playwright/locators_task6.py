"""
Task 6: Wait for product list to load fully
Goal: Use wait_for_load_state() + visibility checks.
Steps:
•	Login.
•	Immediately after clicking Login, call:
o	wait_for_load_state("networkidle")
•	Assert:
o	inventory list is visible
o	at least 6 items are visible
o	images are visible
This teaches you page level stability
"""
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://www.saucedemo.com")
    page.fill("#user-name","standard_user")
    page.fill("#password","secret_sauce")
    page.click("#login-button")
    page.wait_for_load_state("networkidle")
    assert "Products" in page.locator("span.title:has-text('Products')").inner_text()
    inventory_list = page.locator(".inventory_list")
    assert inventory_list.is_visible()
    inventory_items = page.locator(".inventory_list .inventory_item").count()
    assert inventory_items == 6
    images = page.locator(".inventory_item_img img").count()
    inventory_items.first.wait_for()
    assert images == 6
