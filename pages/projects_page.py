from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class ProjectsPage(BasePage):
    ADD_PROJECT_BTN = (By.XPATH, "//*[contains(text(), 'Добавить проект')]")
    TASK_PROJECT_MENU_BTN = (By.XPATH, "//div[contains(text(), 'Проект с задачами')]")
    PROJECT_NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder*='Введите название проекта']")
    SAVE_PROJECT_BTN = (By.XPATH, "//*[@role='button' and contains(., 'Добавить проект с задачами')]")

    def __init__(self, driver) -> None:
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
            self.wait.until(
                EC.presence_of_element_located((By.XPATH, f"//*[text()='{project_name}']"))
            )
            return True
        except TimeoutException:
            return False

    def open_project(self, project_name: str) -> None:
        project_card = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, f"//*[contains(text(), '{project_name}')]"))
        )
        project_card.click()

    def wait_for_board(self) -> None:
        self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//*[contains(text(), 'Новая колонка') or contains(text(), 'Добавить задачу')]")
            )
        )
