
from playwright.sync_api import expect


def test_products_are_displayed(inventory_page):

    # Verify product inventory is available
    expect(inventory_page.page.locator(
        ".inventory_list"
    )).to_be_visible()

    # Sauce Demo standard inventory contains 6 products
    assert inventory_page.get_product_count() == 6


def test_product_names_are_displayed(inventory_page):

    names = inventory_page.get_product_names()

    assert len(names) == 6
    assert "Sauce Labs Backpack" in names


def test_add_product_to_cart(inventory_page):

    inventory_page.add_product_to_cart(
        "Sauce Labs Backpack"
    )

    # Verify cart badge
    assert inventory_page.get_cart_count() == 1


def test_add_multiple_products(inventory_page):

    inventory_page.add_product_to_cart(
        "Sauce Labs Backpack"
    )

    inventory_page.add_product_to_cart(
        "Sauce Labs Bike Light"
    )

    assert inventory_page.get_cart_count() == 2


def test_product_sort_low_to_high(inventory_page):

    inventory_page.sort_products("lohi")

    prices = inventory_page.get_product_prices()

    numeric_prices = [
        float(price.replace("$", ""))
        for price in prices
    ]

    assert numeric_prices == sorted(numeric_prices)
