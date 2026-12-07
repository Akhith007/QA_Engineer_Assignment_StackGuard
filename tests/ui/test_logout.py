
from playwright.sync_api import expect


def test_logout_successfully(inventory_page):
    inventory_page.open_menu()
    inventory_page.logout()

    expect(inventory_page.page).to_have_url(
        "https://www.saucedemo.com/"
    )

    expect(
        inventory_page.page.locator("#login-button")
    ).to_be_visible()


def test_logout_prevents_access_to_inventory(inventory_page):
    inventory_page.open_menu()
    inventory_page.logout()

    inventory_page.page.goto(
        "https://www.saucedemo.com/inventory.html"
    )

    expect(inventory_page.page).to_have_url(
        "https://www.saucedemo.com/"
    )
