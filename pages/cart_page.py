
from playwright.sync_api import Page


class CartPage:

    def __init__(self, page: Page):
        self.page = page

        self.cart_items = page.locator(".cart_item")
        self.product_names = page.locator(".inventory_item_name")
        self.product_prices = page.locator(".inventory_item_price")

        self.checkout_button = page.locator(
            "[data-test='checkout']"
        )

        self.continue_shopping_button = page.locator(
            "[data-test='continue-shopping']"
        )

    def get_cart_product_names(self):
        return self.product_names.all_text_contents()

    def get_cart_product_prices(self):
        return self.product_prices.all_text_contents()

    def get_cart_item_count(self):
        return self.cart_items.count()

    def remove_product(self, product_name):
        product = self.cart_items.filter(
            has=self.page.get_by_text(product_name, exact=True)
        )

        product.get_by_role("button", name="Remove").click()

    def proceed_to_checkout(self):
        self.checkout_button.click()

    def continue_shopping(self):
        self.continue_shopping_button.click()
