from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC

from config import LOGIN, PASSWORD, UI_BASE_URL
from pages.base_page import BasePage


class LoginPage(BasePage):
    HEADER_LOGIN_BUTTON = (By.CLASS_NAME, "sign-in-button")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[type='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password']")
    SUBMIT_BUTTON = (By.XPATH, "//div[text()='Войти']")

    def __init__(self, driver: WebDriver) -> None:
        super().__init__(driver)

    def login(self) -> None:
        self.driver.get(UI_BASE_URL)

        sign_in_button = self.wait.until(
            EC.element_to_be_clickable(self.HEADER_LOGIN_BUTTON)
        )
        sign_in_button.click()

        email_field = self.wait.until(
            EC.visibility_of_element_located(self.EMAIL_INPUT)
        )
        email_field.send_keys(LOGIN)

        password_field = self.wait.until(
            EC.visibility_of_element_located(self.PASSWORD_INPUT)
        )
        password_field.send_keys(PASSWORD)

        self.click_element(self.SUBMIT_BUTTON)
