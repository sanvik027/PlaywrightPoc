def test_login_page_title(setup):
    page = setup
    page.goto("https://www.saucedemo.com/")
    assert page.title() == "Swag Labs"

