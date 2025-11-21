"""
Тестовые данные для автотестов
"""

# URL приложения
BASE_URL = "https://stellarburgers.education-services.ru/"

# Тестовый пользователь для создания заказов
# Примечание: в реальном проекте credentials должны храниться в переменных окружения
TEST_USER = {
    "email": "test_user@example.com",
    "password": "password123"
}

# Ожидаемые URL для проверки переходов
EXPECTED_URLS = {
    "main": "https://stellarburgers.education-services.ru/",
    "feed": "https://stellarburgers.education-services.ru/feed"
}
