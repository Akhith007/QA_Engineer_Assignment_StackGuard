
from playwright.sync_api import expect


def test_cart_contains_selected_product(inventory_page):

    inventory_page.add_product_to_cart(
        "Sauce Labs Backpack"
    )

    inventory_page.open_cart()

    cart_items = inventory_page.page.locator(
        ".cart_item"
    )

    expect(cart_items).to_have_count(1)

    expect(
        inventory_page.page.locator(".inventory_item_name")
    ).to_have_text(["Sauce Labs Backpack"])


def test_remove_product_from_cart(inventory_page):

    inventory_page.add_product_to_cart(
        "Sauce Labs Backpack"
    )

    inventory_page.open_cart()

    from pages.cart_page import CartPage

    cart = CartPage(inventory_page.page)

    cart.remove_product("Sauce Labs Backpack")

    assert cart.get_cart_item_count() == 0


def test_continue_shopping(inventory_page):

    inventory_page.add_product_to_cart(
        "Sauce Labs Backpack"
    )

    inventory_page.open_cart()

    from pages.cart_page import CartPage

    cart = CartPage(inventory_page.page)

    cart.continue_shopping()

    expect(inventory_page.page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )


def test_proceed_to_checkout(inventory_page):

    inventory_page.add_product_to_cart(
        "Sauce Labs Backpack"
    )

    inventory_page.open_cart()

    from pages.cart_page import CartPage

    cart = CartPage(inventory_page.page)

    cart.proceed_to_checkout()

    expect(inventory_page.page).to_have_url(
        "https://www.saucedemo.com/checkout-step-one.html"
    )
