import pytest
import requests
import yaml
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Загружаем настройки из файла config.yaml
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(BASE_DIR, "config", "config.yaml")

with open(CONFIG_PATH, "r", encoding="utf-8") as f:
    config = yaml.safe_load(f)


@pytest.fixture(scope="session")
def auth_token():
    """Берет готовый API-ключ из конфига."""
    token = config.get("api_key")
    assert token, "Токен (api_key) не найден в config.yaml! Добавьте его туда."
    return token


@pytest.fixture(scope="function")
def browser():
    """Фикстура для запуска браузера Chrome."""
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()

    yield driver

    driver.quit()

    
