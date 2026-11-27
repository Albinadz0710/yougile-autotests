from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_open_login_page(browser):
    """Тест 1: Открытие страницы авторизации YouGile"""
    browser.get("https://ru.yougile.com")
    
    # Ждем, пока загрузится страница
    WebDriverWait(browser, 10).until(
        EC.presence_of_element_located((By.TAG_NAME, "body"))
    )
    
    # Проверяем, что мы на странице YouGile
    assert "yougile" in browser.current_url.lower()

    