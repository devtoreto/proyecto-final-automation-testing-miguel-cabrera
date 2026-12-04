
"""Page Object de la pantalla de inicio de sesion."""

import logging

from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utils.saucedemo_helpers import (
    BASE_URL,
    USERNAME,
    PASSWORD,
)

logger = logging.getLogger(__name__)


class LoginPage(BasePage):
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test=error]")

    def open(self):
        self.open_url(BASE_URL)
        return self

    def submit(self, username, password):
        self.write(self.USERNAME_INPUT, username)
        self.write(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

    def login_standard(self):
        self.open()
        self.submit(USERNAME, PASSWORD)
        self.wait_url("/inventory.html")

        logger.info("Inicio de sesion correcto")

    def error(self):
        return self.text(self.ERROR_MESSAGE)
