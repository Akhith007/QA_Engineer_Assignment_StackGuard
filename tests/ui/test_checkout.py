
from playwright.sync_api import expect
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def open_checkout(inventory_page):
    inventory_page.add_product_to_cart("Sauce Labs Backpack")
    inventory_page.open_cart()

    cart = CartPage(inventory_page.page)
    cart.proceed_to_checkout()

    return CheckoutPage(inventory_page.page)


def test_checkout_with_valid_details(inventory_page):
    checkout = open_checkout(inventory_page)

    checkout.enter_customer_details("Akhil", "Test", "560001")
    checkout.continue_checkout()

    expect(inventory_page.page).to_have_url(
        "https://www.saucedemo.com/checkout-step-two.html"
    )


def test_checkout_with_empty_first_name(inventory_page):
    checkout = open_checkout(inventory_page)

    checkout.enter_customer_details("", "Test", "560001")
    checkout.continue_checkout()

    expect(checkout.error_message).to_contain_text(
        "First Name is required"
    )


def test_checkout_with_empty_last_name(inventory_page):
    checkout = open_checkout(inventory_page)

    checkout.enter_customer_details("Akhil", "", "560001")
    checkout.continue_checkout()

    expect(checkout.error_message).to_contain_text(
        "Last Name is required"
    )


def test_checkout_with_empty_postal_code(inventory_page):
    checkout = open_checkout(inventory_page)

    checkout.enter_customer_details("Akhil", "Test", "")
    checkout.continue_checkout()

    expect(checkout.error_message).to_contain_text(
        "Postal Code is required"
    )


def test_complete_order_successfully(inventory_page):
    checkout = open_checkout(inventory_page)

    checkout.enter_customer_details("Akhil", "Test", "560001")
    checkout.continue_checkout()
    checkout.finish_checkout()

    expect(checkout.complete_header).to_have_text(
        "Thank you for your order!"
    )


def test_checkout_overview_displays_selected_product(inventory_page):
    checkout = open_checkout(inventory_page)

    checkout.enter_customer_details("Akhil", "Test", "560001")
    checkout.continue_checkout()

    expect(
        inventory_page.page.locator(".inventory_item_name")
    ).to_have_text(["Sauce Labs Backpack"])



def test_checkout_cancel_returns_to_cart(inventory_page):
    checkout = open_checkout(inventory_page)

    checkout.cancel_checkout()

    expect(inventory_page.page).to_have_url(
        "https://www.saucedemo.com/cart.html"
    )

    # Verify the previously selected product is still in the cart
    expect(
        inventory_page.page.locator(".inventory_item_name")
    ).to_have_text(["Sauce Labs Backpack"])



def test_order_confirmation_back_to_products(inventory_page):
    checkout = open_checkout(inventory_page)

    checkout.enter_customer_details("Akhil", "Test", "560001")
    checkout.continue_checkout()
    checkout.finish_checkout()

    checkout.back_home_button.click()

    expect(inventory_page.page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )
