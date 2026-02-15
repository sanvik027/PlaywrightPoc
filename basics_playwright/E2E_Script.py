from playwright.sync_api import sync_playwright

with sync_playwright()as p:
    browser = p.chromium.launch(headless =False)
    context = browser.new_context()
    page = context.new_page()

    # step 1 : Login
    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name","standard_user")
    page.fill("#password","secret_sauce")
    page.click("#login-button")
    assert "inventory" in page.url

    # Step 2: Add item to cart
    page.click("#add-to-cart-sauce-labs-backpack")

    # Step 3: Go to cart
    page.click("//a[@class='shopping_cart_link']")
    assert page.locator(".cart_item").count() == 1
    # Step 4: Checkout
    page.click("#checkout")
    # Step 5: Fill checkout info
    page.fill("#first-name","Dhulia")
    page.fill("#last-name","Janda")
    page.fill("#postal-code","32219")
    page.click("#continue")
    # Step 6: Finish order
    page.click("#finish")
    # Step 7: Assert order completion
    success_text = page.locator("//h2[@class='complete-header']").inner_text()
    assert "Thank you" in success_text
    print("E2E Test Passed!")

    browser.close()








