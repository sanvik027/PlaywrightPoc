from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://www.saucedemo.com")
    page.fill("#user-name","standard_user")
    page.fill("#password","secret_sauce")
    page.click("[data-test='login-button']")
    first_name= page.locator(".inventory_item_name").first.inner_text()
    print(first_name)
    first_product_price = page.locator(".inventory_item_price").first.inner_text()
    print(first_product_price)
    drop_down = page.locator(".product_sort_container")
    drop_down.select_option("az")

    page.click("#add-to-cart-sauce-labs-backpack")
    page.click("[data-test*='shopping-cart-link']")

    context.close()
    browser.close()


