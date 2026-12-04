
"""Page Object del catalogo de productos."""

import logging

from selenium.webdriver.common.by import By

from pages.base_page import BasePage

logger = logging.getLogger(__name__)


class InventoryPage(BasePage):
    TITLE = (By.CSS_SELECTOR, ".title")
    LOGO = (By.CSS_SELECTOR, ".app_logo")
    PRODUCTS = (By.CSS_SELECTOR, ".inventory_item")
    MENU = (By.ID, "react-burger-menu-btn")
    SORT = (By.CSS_SELECTOR, ".product_sort_container")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")
    CART_LINK = (By.CSS_SELECTOR, ".shopping_cart_link")

    def title(self):
        return self.text(self.TITLE)

    def logo(self):
        return self.text(self.LOGO)

    def product_count(self):
        self.visible(self.PRODUCTS)
        return len(self.elements(self.PRODUCTS))

    def menu_visible(self):
        return self.is_visible(self.MENU)

    def sort_visible(self):
        return self.is_visible(self.SORT)

    def first_product(self):
        return self.visible(self.PRODUCTS)

    def first_product_name(self):
        return self.first_product().find_element(
            By.CSS_SELECTOR,
            ".inventory_item_name",
        ).text

    def first_product_price(self):
        return self.first_product().find_element(
            By.CSS_SELECTOR,
            ".inventory_item_price",
        ).text

    def add_first_product(self):
        product = self.first_product()

        name = product.find_element(
            By.CSS_SELECTOR,
            ".inventory_item_name",
        ).text

        product.find_element(
            By.CSS_SELECTOR,
            "button.btn_inventory",
        ).click()

        logger.info("Producto agregado: %s", name)

        return name

    def cart_count(self):
        return int(self.text(self.CART_BADGE))

    def open_cart(self):
        self.click(self.CART_LINK)
        self.wait_url("/cart.html")
