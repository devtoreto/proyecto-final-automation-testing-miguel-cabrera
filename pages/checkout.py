
"""Page Object de las pantallas del proceso de compra."""

import logging

from selenium.webdriver.common.by import By

from pages.base_page import BasePage

logger = logging.getLogger(__name__)


class CheckoutPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")

    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")

    TITLE = (By.CSS_SELECTOR, ".title")

    PRODUCT_NAMES = (
        By.CSS_SELECTOR,
        ".cart_item .inventory_item_name",
    )

    TOTAL = (By.CSS_SELECTOR, ".summary_total_label")

    CONFIRMATION = (
        By.CSS_SELECTOR,
        ".complete-header",
    )

    ERROR = (
        By.CSS_SELECTOR,
        "[data-test=error]",
    )

    def title(self):
        return self.text(self.TITLE)

    def fill_information(
        self,
        first_name,
        last_name,
        postal_code,
    ):
        self.write(self.FIRST_NAME, first_name)
        self.write(self.LAST_NAME, last_name)
        self.write(self.POSTAL_CODE, postal_code)

        logger.info("Datos del comprador ingresados")

    def continue_checkout(self):
        self.click(self.CONTINUE_BUTTON)
        self.wait_url("/checkout-step-two.html")

    def submit_information(self):
        self.click(self.CONTINUE_BUTTON)

    def product_names(self):
        return [
            element.text
            for element in self.elements(self.PRODUCT_NAMES)
        ]

    def total(self):
        return self.text(self.TOTAL)

    def finish(self):
        self.click(self.FINISH_BUTTON)
        self.wait_url("/checkout-complete.html")

        logger.info("Proceso de compra finalizado")

    def confirmation(self):
        return self.text(self.CONFIRMATION)

    def error(self):
        return self.text(self.ERROR)
