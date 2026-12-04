from selenium.webdriver.common.by import By
from utils.saucedemo_helpers import BASE_URL, wait_visible, wait_clickable

class LoginPage:
    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(BASE_URL)
        return self

    def submit(self, username, password):
        wait_visible(self.driver, (By.ID, "user-name")).send_keys(username)
        wait_visible(self.driver, (By.ID, "password")).send_keys(password)
        wait_clickable(self.driver, (By.ID, "login-button")).click()

    def error(self):
        return wait_visible(self.driver, (By.CSS_SELECTOR, "[data-test=error]")).text
