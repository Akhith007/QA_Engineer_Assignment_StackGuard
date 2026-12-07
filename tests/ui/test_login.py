
from playwright.sync_api import expect


def test_valid_login(login_page):

    login_page.login("standard_user", "secret_sauce")

    expect(login_page.page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )

    expect(
        login_page.page.locator(".inventory_list")
    ).to_be_visible()


def test_invalid_password(login_page):

    login_page.login("standard_user", "wrong_password")

    expect(login_page.error_message).to_be_visible()

    expect(login_page.error_message).to_contain_text(
        "Username and password do not match"
    )


def test_locked_out_user(login_page):

    login_page.login("locked_out_user", "secret_sauce")

    expect(login_page.error_message).to_be_visible()

    expect(login_page.error_message).to_contain_text(
        "Sorry, this user has been locked out"
    )


def test_empty_username(login_page):

    login_page.login("", "secret_sauce")

    expect(login_page.error_message).to_be_visible()

    expect(login_page.error_message).to_contain_text(
        "Username is required"
    )
