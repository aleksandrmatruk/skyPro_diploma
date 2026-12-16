from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage

class ProjectsPage(BasePage):
    ADD_PROJECT_BTN = (By.XPATH, "//*[contains(text(), 'Добавить проект')]")
    TASK_PROJECT_MENU_BTN = (By.XPATH, "//div[contains(text(), 'Проект с задачами')]")
    PROJECT_NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder*='Введите название проекта']")
    SAVE_PROJECT_BTN = (By.XPATH, "//*[@role='button' and contains(., 'Добавить проект с задачами')]")

    def __init__(self, driver: WebDriver) -> None:
        super().__init__(driver)

    def click_add_project(self) -> None:
        self.click_element(self.ADD_PROJECT_BTN)

    def click_task_project_type(self) -> None:
        self.click_element(self.TASK_PROJECT_MENU_BTN)

    def fill_project_name(self, name: str) -> None:
        input_field = self.find_element(self.PROJECT_NAME_INPUT)
        input_field.send_keys(name)

    def click_save_project(self) -> None:
        self.click_element(self.SAVE_PROJECT_BTN)

    def is_project_displayed(self, project_name: str) -> bool:
        try:
            self.wait.until(EC.presence_of_element_located((By.XPATH, f"//*[text()='{project_name}']")))
            return True
        except:
            return False
