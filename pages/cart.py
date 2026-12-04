
"""Page Object del carrito de compras."""

import logging

from selenium.webdriver.common.by import By

from pages.base_page import BasePage

logger = logging.getLogger(__name__)


class CartPage(BasePage):
    TITLE = (By.CSS_SELECTOR, ".title")

    PRODUCT_NAMES = (
        By.CSS_SELECTOR,
        ".cart_item .inventory_item_name",
    )

    REMOVE_BUTTONS = (
        By.CSS_SELECTOR,
        ".cart_item button",
    )

    CHECKOUT_BUTTON = (By.ID, "checkout")

    def title(self):
        return self.text(self.TITLE)

    def product_names(self):
        return [
            element.text
            for element in self.elements(self.PRODUCT_NAMES)
        ]

    def product_count(self):
        return len(self.product_names())

    def remove_first_product(self):
        buttons = self.elements(self.REMOVE_BUTTONS)

        if buttons:
            buttons[0].click()
            logger.info("Producto eliminado del carrito")

    def checkout(self):
        self.click(self.CHECKOUT_BUTTON)
        self.wait_url("/checkout-step-one.html")
