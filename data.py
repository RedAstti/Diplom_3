"""
Тестовые данные для автотестов
"""


class URLs:
    """URL адреса приложения"""
    BASE = "https://stellarburgers.education-services.ru/"
    MAIN = BASE
    FEED = f"{BASE}feed"
    LOGIN = f"{BASE}login"
    REGISTER = f"{BASE}register"


class TestUser:
    """Тестовый пользователь для создания заказов"""
    # Примечание: в реальном проекте credentials должны храниться в переменных окружения
    EMAIL = "test_user@example.com"
    PASSWORD = "password123"
