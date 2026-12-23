import allure
import pytest

from api_client import YouGileApi
from config import COLUMN_ID

api = YouGileApi()


@allure.title("Получение списка пользователей")
@allure.story("API Пользователи")
@pytest.mark.api
def test_get_users() -> None:
    with allure.step("Отправка GET запроса на /users"):
        response = api.get_users()

    with allure.step("Проверка статус-кода 200"):
        assert response.status_code == 200


@allure.title("Создание задачи с валидными данными")
@allure.story("API Задачи")
@pytest.mark.api
def test_create_task_positive() -> None:
    with allure.step("Отправка POST запроса на /tasks"):
        response = api.create_task("Автотестовая задача", COLUMN_ID)

    with allure.step("Проверка статус-кода 201"):
        assert response.status_code == 201

    with allure.step("Проверка наличия ID в ответе"):
        assert "id" in response.json()


@allure.title("Создание задачи с пустым названием")
@allure.story("API Задачи")
@pytest.mark.api
def test_create_task_negative_empty_title() -> None:
    with allure.step("Отправка POST запроса с пустым title"):
        response = api.create_task("", COLUMN_ID)

    with allure.step("Проверка статус-кода 400"):
        assert response.status_code == 400


@allure.title("Получение списка проектов")
@allure.story("API Проекты")
@pytest.mark.api
def test_get_projects() -> None:
    with allure.step("Отправка GET запроса на /projects"):
        response = api.get_projects()

    with allure.step("Проверка статус-кода 200"):
        assert response.status_code == 200


@allure.title("Получение списка пользователей с невалидным токеном")
@allure.story("API Пользователи")
@pytest.mark.api
def test_get_users_invalid_token() -> None:
    with allure.step("Отправка GET запроса с неверным токеном"):
        response = api.get_users_with_token("invalid_token_123")

    with allure.step("Проверка статус-кода 401"):
        assert response.status_code == 401
