"""
Локаторы для страницы входа (LoginPage)
"""
from selenium.webdriver.common.by import By


class LoginPageLocators:
    """Локаторы страницы входа"""
    
    # Локаторы формы входа
    EMAIL_INPUT = (By.XPATH, "//input[@name='name']")
    PASSWORD_INPUT = (By.XPATH, "//input[@name='Пароль' or @type='password']")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти')]")
    
    # Кнопка "Личный Кабинет" (для проверки успешного входа)
    ACCOUNT_BUTTON = (By.XPATH, "//p[contains(text(), 'Личный Кабинет')]")
    LOGIN_BUTTON_MAIN = (By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]")
