""" Task 7: Validate image visibility for all products
Goal: Practice looping + is_visible().
Steps:
•	Login.
•	Get all product images.
•	Loop through each:
o	assert it is visible
o	assert it has a non empty src attribute
This builds confidence with collections + state checks."""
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
    images = page.locator(".inventory_item_img img")
    count = images.count()
    for i in range(count):
        img = images.nth(i)
        assert img.is_visible()
        assert img.get_attribute("src") != ""



