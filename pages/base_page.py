from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    def find_element(self, locator: tuple[str, str]):
        return self.wait.until(EC.presence_of_element_located(locator))

    def click_element(self, locator: tuple[str, str]):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()
