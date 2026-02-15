from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.saucedemo.com")
    page.fill("#user-name","standard_user")
    page.fill("#password","secret_sauce")
    page.click("#login-button")

    # get all the product names and assert it
    product_names = page.locator(".inventory_list .inventory_item_name").all_inner_texts()
    assert len(product_names) == 6

    # select price inside each product cart and sort it in descending order
    prices = page.locator(".pricebar > div.inventory_item_price").all_inner_texts()
    price =[float(price.replace("$",""))for price in prices]
    sorted_price = sorted(price)
    print(sorted_price)

    #Select the “Add to cart” button inside each product card and click each
    buttons = page.locator(".inventory_item .pricebar button")
    count = buttons.count()

    for i in range(count):
        buttons.nth(i).click()

    # Select the description inside each product card
    description = page.locator(".inventory_item .inventory_item_description .inventory_item_desc").all_inner_texts()
    print(description)

    add_cart_btn = page.locator(".inventory_item:nth-of-type(1) .pricebar button")





