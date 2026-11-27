import requests
import pytest

@pytest.fixture
def base_url():
    return "https://yougile.com/api-v2"

# ФИКСТУРА ДЛЯ СОЗДАНИЯ ПРОЕКТА (чтобы тесты были независимыми)
@pytest.fixture
def created_project(auth_token, base_url):
    """Создает проект перед тестом и возвращает его ID."""
    headers = {"Authorization": f"Bearer {auth_token}", "Content-Type": "application/json"}
    payload = {"title": "Проект для теста (авто)"}
    response = requests.post(f"{base_url}/projects", headers=headers, json=payload)
    
    assert response.status_code == 201, "Не удалось создать проект в предусловии"
    return response.json().get("id")

# ==========================================
# ПОЗИТИВНЫЕ ТЕСТЫ (3 штуки)
# ==========================================

def test_create_project(auth_token, base_url):
    """Тест 1: Создание проекта (Позитивный)"""
    headers = {"Authorization": f"Bearer {auth_token}", "Content-Type": "application/json"}
    payload = {"title": "Новый проект из автотеста"}
    
    response = requests.post(f"{base_url}/projects", headers=headers, json=payload)
    
    assert response.status_code == 201
    assert "id" in response.json()

def test_create_board(auth_token, base_url, created_project):
    """Тест 2: Создание доски в проекте (Позитивный)"""
    headers = {"Authorization": f"Bearer {auth_token}", "Content-Type": "application/json"}
    payload = {"title": "Новая доска (авто)", "projectId": created_project}
    
    response = requests.post(f"{base_url}/boards", headers=headers, json=payload)
    
    assert response.status_code == 201
    assert "id" in response.json()

def test_create_column(auth_token, base_url, created_project):
    """Тест 3: Создание колонки на доске (Позитивный)"""
    headers = {"Authorization": f"Bearer {auth_token}", "Content-Type": "application/json"}
    
    # Сначала создаем доску
    board_payload = {"title": "Доска для колонки (авто)", "projectId": created_project}
    board_response = requests.post(f"{base_url}/boards", headers=headers, json=board_payload)
    board_id = board_response.json().get("id")
    
    # Теперь создаем колонку
    column_payload = {"title": "Новая колонка (авто)", "boardId": board_id}
    response = requests.post(f"{base_url}/columns", headers=headers, json=column_payload)
    
    assert response.status_code == 201
    assert "id" in response.json()

# ==========================================
# НЕГАТИВНЫЕ ТЕСТЫ (2 штуки)
# ==========================================

def test_create_project_without_token(base_url):
    """Тест 4: Создание проекта без токена (Негативный)"""
    headers = {"Content-Type": "application/json"}
    payload = {"title": "Проект без токена"}
    
    response = requests.post(f"{base_url}/projects", headers=headers, json=payload)
    
    assert response.status_code == 401
    assert "error" in response.json()

def test_create_project_with_empty_title(auth_token, base_url):
    """Тест 5: Создание проекта с пустым названием (Негативный)"""
    headers = {"Authorization": f"Bearer {auth_token}", "Content-Type": "application/json"}
    payload = {"title": ""}
    
    response = requests.post(f"{base_url}/projects", headers=headers, json=payload)
    
    assert response.status_code == 400
    assert "error" in response.json()

    