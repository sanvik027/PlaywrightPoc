""" Task 4: Validate cart badge visibility rules
Goal: Practice is_visible() + conditional checks.
Steps:
•	Login.
•	Assert cart badge is not visible initially.
•	Add one item.
•	Assert cart badge becomes visible.
•	Remove the item.
•	Assert cart badge becomes hidden again.
This teaches you how to handle elements that appear/disappear. """

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://www.saucedemo.com")
    page.fill("input[name='user-name']", "standard_user")
    page.fill("input[name='password']", "secret_sauce")
    page.click("[data-test='login-button']")

    # Badge should not exist initially
    shopping_cart_badge = page.locator("[data-test='shopping-cart-badge']")
    assert shopping_cart_badge.count() == 0

    # Add item
    add_cart_btn = page.locator("[data-test='add-to-cart-sauce-labs-backpack']")
    add_cart_btn.click()

    # Badge should appear
    shopping_cart_badge.wait_for()
    assert shopping_cart_badge.is_visible()

    # Remove item
    remove_btn = page.locator("[data-test='remove-sauce-labs-backpack']")
    remove_btn.click()

    # Badge should disappear again
    assert shopping_cart_badge.count() == 0