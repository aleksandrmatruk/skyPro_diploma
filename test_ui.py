import time

import allure
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.projects_page import ProjectsPage


@pytest.fixture(scope="function")
def driver() -> webdriver.Chrome:
    """Фикстура для запуска браузера Chrome."""
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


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
def test_project_is_displayed(driver: webdriver.Chrome) -> None:
    login_page = LoginPage(driver)
    projects_page = ProjectsPage(driver)
    project_name = "Автотестовый проект"

    with allure.step("Авторизация"):
        login_page.login()

    with allure.step("Проверка, что созданный проект отображается в списке"):
        assert projects_page.is_project_displayed(project_name), f"Проект '{project_name}' не найден на странице!"


@allure.title("Переход в созданный проект")
@allure.story("UI Проекты")
@pytest.mark.ui
def test_open_project(driver: webdriver.Chrome) -> None:
    login_page = LoginPage(driver)
    project_name = "Автотестовый проект"

    with allure.step("Авторизация"):
        login_page.login()

    with allure.step("Клик по карточке проекта"):
        project_card = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, f"//*[contains(text(), '{project_name}')]"))
        )
        project_card.click()

    with allure.step("Проверка, что открылась доска проекта"):
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Новая колонка') or contains(text(), 'Добавить задачу')]"))
        )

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

    with allure.step("Проверка, что появилось окно авторизации"):
        # Ищем ЛЮБОЙ элемент (div, button, a) с текстом "Войти"
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.XPATH, "//*[text()='Войти']"))
        )