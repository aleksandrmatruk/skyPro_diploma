import allure
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.login_page import LoginPage
from pages.projects_page import ProjectsPage


@pytest.fixture(scope="function")
def driver() -> webdriver.Chrome:
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def ensure_project(driver: webdriver.Chrome) -> None:
    login_page = LoginPage(driver)
    projects_page = ProjectsPage(driver)
    login_page.login()

    project_name = "Автотестовый проект"
    if not projects_page.is_project_displayed(project_name):
        projects_page.click_add_project()
        projects_page.click_task_project_type()
        projects_page.fill_project_name(project_name)
        projects_page.click_save_project()


@allure.title("Успешная авторизация в YouGile")
@allure.story("UI Авторизация")
@pytest.mark.ui
def test_successful_login(driver: webdriver.Chrome) -> None:
    login_page = LoginPage(driver)

    with allure.step("Выполнение авторизации"):
        login_page.login()

    with allure.step("Проверка успешного входа"):
        assert "team" in driver.current_url


@allure.title("Создание нового проекта")
@allure.story("UI Проекты")
@pytest.mark.ui
def test_create_project(driver: webdriver.Chrome) -> None:
    login_page = LoginPage(driver)
    projects_page = ProjectsPage(driver)
    project_name = "Автотестовый проект"

    with allure.step("Авторизация"):
        login_page.login()

    with allure.step("Нажатие на кнопку 'Добавить проект'"):
        projects_page.click_add_project()

    with allure.step("Выбор типа проекта 'Проект с задачами'"):
        projects_page.click_task_project_type()

    with allure.step("Ввод названия проекта"):
        projects_page.fill_project_name(project_name)

    with allure.step("Сохранение проекта"):
        projects_page.click_save_project()

    with allure.step("Проверка, что проект создан"):
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, f"//*[text()='{project_name}']"))
        )


@allure.title("Отображение созданного проекта на странице")
@allure.story("UI Проекты")
@pytest.mark.ui
def test_project_is_displayed(ensure_project, driver: webdriver.Chrome) -> None:
    projects_page = ProjectsPage(driver)
    project_name = "Автотестовый проект"

    with allure.step("Проверка, что созданный проект отображается в списке"):
        assert projects_page.is_project_displayed(project_name), f"Проект '{project_name}' не найден на странице"


@allure.title("Переход в созданный проект")
@allure.story("UI Проекты")
@pytest.mark.ui
def test_open_project(ensure_project, driver: webdriver.Chrome) -> None:
    projects_page = ProjectsPage(driver)
    project_name = "Автотестовый проект"

    with allure.step("Клик по карточке проекта"):
        projects_page.open_project(project_name)

    with allure.step("Проверка, что открылась доска проекта"):
        projects_page.wait_for_board()


@allure.title("Выход из аккаунта")
@allure.story("UI Авторизация")
@pytest.mark.ui
def test_logout(driver: webdriver.Chrome) -> None:
    login_page = LoginPage(driver)

    with allure.step("Авторизация"):
        login_page.login()
        WebDriverWait(driver, 10).until(EC.url_contains("team"))

    with allure.step("Клик по аватару 'Мой профиль'"):
        profile_menu = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "[data-testid='profile-menu-item']"))
        )
        profile_menu.click()

    with allure.step("Нажатие на кнопку 'Выход из аккаунта'"):
        logout_btn = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//*[contains(text(), 'Выход из аккаунта')]"))
        )
        logout_btn.click()

    with allure.step("Проверка, что пользователь вышел из аккаунта"):
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//*[text()='Войти']"))
        )
