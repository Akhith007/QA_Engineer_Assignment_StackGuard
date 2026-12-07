
from playwright.sync_api import Page


class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page

        # Customer information fields
        self.first_name = page.locator("#first-name")
        self.last_name = page.locator("#last-name")
        self.postal_code = page.locator("#postal-code")

        # Checkout buttons
        self.continue_button = page.locator("#continue")
        self.cancel_button = page.locator("#cancel")
        self.finish_button = page.locator("#finish")
        self.back_home_button = page.locator("#back-to-products")

        # Error and confirmation messages
        self.error_message = page.locator("[data-test='error']")
        self.complete_header = page.locator(".complete-header")

    def enter_customer_details(self, first, last, postal):
        self.first_name.fill(first)
        self.last_name.fill(last)
        self.postal_code.fill(postal)

    def continue_checkout(self):
        self.continue_button.click()

    def finish_checkout(self):
        self.finish_button.click()

    def cancel_checkout(self):
        self.cancel_button.click()

    def get_error_message(self):
        return self.error_message.inner_text()
