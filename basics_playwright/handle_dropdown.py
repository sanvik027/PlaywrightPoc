from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name","standard_user")
    page.fill("#password","secret_sauce")
    page.click("#login-button")

    assert "inventory" in page.url

    # Locate dropdown
    dropdown = page.locator(".product_sort_container")

    # sort A-Z
    dropdown.select_option("az")

    # Validate Sorting A-Z
    inventory_items = page.locator("div.inventory_item_name").all_inner_texts()
    assert inventory_items == sorted(inventory_items)

    # sort Z-A
    dropdown.select_option("za")

    # Validate Sorting Z-A
    inventory_items = page.locator("div.inventory_item_name").all_inner_texts()
    assert inventory_items == sorted(inventory_items,reverse=True)

    # sort price Low-High
    dropdown.select_option("lohi")
    prices_test= page.locator("div.inventory_item_price").all_inner_texts()
    prices = [float(price.replace("$", "")) for price in prices_test]
    assert prices == sorted(prices)

    # sort price High-Low
    dropdown.select_option("hilo")
    prices_test = page.locator("div.inventory_item_price").all_inner_texts()
    prices = [float(price.replace("$", "")) for price in prices_test]
    assert prices == sorted(prices,reverse=True)

    context.close()
    browser.close()
