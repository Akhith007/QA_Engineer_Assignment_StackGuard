
from playwright.sync_api import Page


class InventoryPage:

    def __init__(self, page: Page):
        self.page = page

        # Page locators
        self.inventory_items = page.locator(".inventory_item")
        self.product_names = page.locator(".inventory_item_name")
        self.product_prices = page.locator(".inventory_item_price")
        self.sort_dropdown = page.locator(".product_sort_container")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_link = page.locator(".shopping_cart_link")

    def get_product_count(self):
        return self.inventory_items.count()

    def get_product_names(self):
        return self.product_names.all_text_contents()

    def get_product_prices(self):
        return self.product_prices.all_text_contents()

    def add_product_to_cart(self, product_name):
        product = self.inventory_items.filter(
            has=self.page.get_by_text(product_name, exact=True)
        )
        product.get_by_role("button", name="Add to cart").click()

    def remove_product_from_cart(self, product_name):
        product = self.inventory_items.filter(
            has=self.page.get_by_text(product_name, exact=True)
        )
        product.get_by_role("button", name="Remove").click()

    def sort_products(self, option):
        self.sort_dropdown.select_option(option)

    def get_cart_count(self):
        if self.cart_badge.count() == 0:
            return 0

        return int(self.cart_badge.inner_text())

    def open_cart(self):
        self.cart_link.click()
        
    
    def open_menu(self):
        self.page.locator("#react-burger-menu-btn").click()

    def logout(self):
        self.page.locator("#logout_sidebar_link").click()

