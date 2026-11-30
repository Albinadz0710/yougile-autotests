# Дипломный проект: Автотесты для YouGile

Проект содержит автоматизированные тесты (API и UI) для платформы YouGile, написанные на Python. 

## Стек технологий

* Python 3.15
* Pytest
* Requests (для API-тестов)
* Selenium WebDriver (для UI-тестов)
* Allure (для отчетов)

## Структура проекта

* `config/` — настройки проекта. Файл `config.yaml` с реальными паролями **не хранится в Git**.
* `tests/api/` — 5 API-автотестов.
* `tests/ui/` — 6 UI-автотестов.
* `conftest.py` — фикстуры.
* `requirements.txt` — список зависимостей.

## Инструкция по настройке и запуску

### 1. Клонирование репозитория

```bash
git clone https://github.com/Albinadz0710/yougile-autotests.git
cd yougile-autotests
```

### 2.Создание виртуального окружения
```bash
python -m venv venv
# Для Windows:
venv\Scripts\activate
# Для Mac/Linux:
source venv/bin/activate
```

### 3. Установка зависимостей
```bash
pip install -r requirements.txt
```

### 4.  Настройка окружения (Секреты)
Создайте файл config/config.yaml и заполните его своими данными:

```yaml
base_url: "https://ru.yougile.com/api-v2"
login: "ваш_email@example.com"
password: "ваш_пароль"
company_id: "ваш_id_компании
api_key: "ваш_api_ключ"
ui_url: "https://ru.yougile.com"
```

### 5. Запуск тестов

```bash
# Запуск всех тестов
pytest tests/ -v

# Запуск только API-тестов
pytest tests/api -v

# Запуск только UI-тестов
pytest tests/ui -v
```

### 6. Генерация отчета Allure
```bash
pytest tests/ --alluredir=allure-results
allure serve allure-results
```

Автор
Альбина (Дипломный проект QA)



