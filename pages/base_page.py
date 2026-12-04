
"""Clase base para las interacciones del framework con Selenium."""

import logging

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from utils.saucedemo_helpers import TIMEOUT, pause


logger = logging.getLogger(__name__)


class BasePage:
    """Centraliza las operaciones comunes de los Page Objects."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)

    def open_url(self, url):
        self.driver.get(url)
        self.wait_document_ready()
        return self

    def wait_document_ready(self):
        self.wait.until(
            lambda driver: driver.execute_script(
                "return document.readyState"
            ) == "complete"
        )

    def visible(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def click(self, locator):
        pause(self.driver)

        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )

        logger.info(
            "Click sobre %s | URL anterior: %s",
            locator,
            self.driver.current_url,
        )

        element.click()

    def write(self, locator, value):
        element = self.visible(locator)
        element.clear()

        if value:
            element.send_keys(value)

        self.wait.until(
            lambda driver: driver.find_element(
                *locator
            ).get_attribute("value") == str(value)
        )

    def text(self, locator):
        return self.visible(locator).text

    def elements(self, locator):
        return self.driver.find_elements(*locator)

    def is_visible(self, locator):
        return self.visible(locator).is_displayed()

    def wait_url(self, fragment):
        try:
            self.wait.until(
                EC.url_contains(fragment)
            )

            self.wait_document_ready()

            logger.info(
                "Navegacion correcta: %s",
                self.driver.current_url,
            )

        except TimeoutException as error:
            message = (
                f"URL esperada: {fragment} | "
                f"URL actual: {self.driver.current_url}"
            )

            logger.error(message)

            raise TimeoutException(message) from error

    def current_url(self):
        return self.driver.current_url
