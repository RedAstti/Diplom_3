"""
Локаторы для страницы регистрации (RegistrationPage)
"""
from selenium.webdriver.common.by import By


class RegistrationPageLocators:
    """Локаторы страницы регистрации"""
    
    # Локаторы формы регистрации
    NAME_INPUT = (By.XPATH, "//label[text()='Имя']/following-sibling::input")
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    PASSWORD_INPUT = (By.XPATH, "//input[@type='password']")
    REGISTER_BUTTON = (By.XPATH, "//button[contains(text(), 'Зарегистрироваться')]")
    
    # Ссылка "Войти"
    LOGIN_LINK = (By.XPATH, "//a[contains(text(), 'Войти')]")
    
    # Сообщение об ошибке
    PASSWORD_ERROR = (By.XPATH, "//p[contains(text(), 'Некорректный пароль')]")
