# Автотестирование YouGile

Проект посвящён автоматизации тестирования веб-сервиса управления задачами **YouGile**.  
В рамках работы реализованы API- и UI-автотесты, покрывающие ключевые пользовательские сценарии.
Тесты написаны на Python с использованием `pytest`, `requests`, `Selenium` и `Allure`.

## Цель

Проверить корректность работы ключевых функций YouGile через API и веб-интерфейс, а также продемонстрировать навыки построения тестового фреймворка.

## Объект тестирования

- **API**: `https://ru.yougile.com/api-v2`
- **UI**: `https://ru.yougile.com/`

### Протестированные функции

| Область | Функции |
|---|---|
| Пользователи | Получение списка пользователей (позитивный и негативный сценарии) |
| Проекты | Получение списка проектов, создание проекта, отображение, переход в проект |
| Задачи | Создание задачи с валидными данными, создание задачи с пустым названием |
| Авторизация | Успешный вход, выход из аккаунта |

## Стек технологий

- Python 3.14
- pytest 9.2.0
- requests 2.34.2
- Selenium 4.53.0
- allure-pytest 2.16.2
- python-dotenv 1.2.4

## Архитектура проекта

```
yougile_autotests/
├── pages/                  # PageObject-модели
│   ├── base_page.py        # Базовые методы работы с WebDriver
│   ├── login_page.py       # Страница авторизации
│   └── projects_page.py    # Страница проектов
├── .env.example            # Шаблон переменных окружения
├── .gitignore              # Исключения для Git
├── api_client.py           # Клиент для работы с API YouGile
├── config.py               # Загрузка переменных окружения
├── pytest.ini              # Конфигурация pytest и маркеры
├── requirements.txt        # Зависимости проекта
├── test_api.py             # API-тесты
├── test_ui.py              # UI-тесты
└── README.md               # Описание проекта
```

## Настройка и запуск

### 1. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 2. Настройка окружения

Скопируй `.env.example` в `.env` и заполни значения:

```bash
cp .env.example .env
```

```env
BASE_URL="https://ru.yougile.com/api-v2"
UI_BASE_URL="https://ru.yougile.com/"
TOKEN="ваш_api_токен"
COLUMN_ID="id_колонки_для_создания_задач"
LOGIN="ваш_email"
PASSWORD="ваш_пароль"
```

### 3. Запуск тестов

```bash
# Все тесты
pytest

# Только API
pytest -m api

# Только UI
pytest -m ui

# С отчётом Allure
pytest --alluredir=allure-results
allure serve allure-results
```

## Результаты тестирования

На текущий момент выполнено **10 автотестов**:

| Набор | Количество | Результат |
|---|---|---|
| API-тесты (`test_api.py`) | 5 | ✅ 5 passed |
| UI-тесты (`test_ui.py`) | 5 | ✅ 5 passed |
| **Итого** | **10** | **✅ 100% passed** |

Общее время выполнения: ~1 мин 40 сек.


## Безопасность

- Секреты (токен, логин, пароль) хранятся в `.env`, `.env` добавлен в `.gitignore` и не попадает в репозиторий, 
в репозитории есть `.env.example` с пустыми значениями.


## Ссылки

- Тест-план: *https://matruk-alex.yonote.ru/share/eee24062-146b-458f-8711-7c9fd5374be0*
- Репозиторий GitHub: *https://github.com/aleksandrmatruk/skyPro_diploma*
- Отчёт Allure: 
![Снимок экрана 2026-12-16 142025.png](../../../matru/OneDrive/%D0%98%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F/Screenshots/%D0%A1%D0%BD%D0%B8%D0%BC%D0%BE%D0%BA%20%D1%8D%D0%BA%D1%80%D0%B0%D0%BD%D0%B0%202026-12-16%20142025.png)