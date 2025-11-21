from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Page Object для страницы входа"""
    
    # URL
    URL = "https://stellarburgers.education-services.ru/login"
    
    # Локаторы формы входа (из Sprint5)
    EMAIL_INPUT = (By.XPATH, "//input[@name='name']")
    PASSWORD_INPUT = (By.XPATH, "//input[@name='Пароль' or @type='password']")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти')]")
    
    # Кнопка "Личный Кабинет" (для проверки успешного входа)
    ACCOUNT_BUTTON = (By.XPATH, "//p[contains(text(), 'Личный Кабинет')]")
    
    def open_login_page(self):
        """Открыть страницу входа"""
        self.open(self.URL)
    
    def input_email(self, email):
        """Ввести email"""
        email_field = self.find_element(self.EMAIL_INPUT)
        email_field.clear()
        email_field.send_keys(email)
    
    def input_password(self, password):
        """Ввести пароль"""
        password_field = self.find_element(self.PASSWORD_INPUT)
        password_field.clear()
        password_field.send_keys(password)
    
    def click_login_button(self):
        """Нажать кнопку 'Войти'"""
        self.click_element(self.LOGIN_BUTTON)

    def login(self, email, password):
        """Выполнить вход в систему с проверкой успешной авторизации"""
        self.input_email(email)
        self.input_password(password)
        self.click_login_button()
        self.wait_for_login_button_invisibility()
    
    def wait_for_account_button_visibility(self):
        """Дождаться появления кнопки 'Личный Кабинет' (признак успешного входа)"""
        self.is_element_visible(self.ACCOUNT_BUTTON, timeout=10)
    
    def wait_for_login_button_invisibility(self):
        """Дождаться исчезновения кнопки 'Войти в аккаунт' (признак успешного входа)"""
        LOGIN_BUTTON_MAIN = (By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]")
        self.is_element_invisible(LOGIN_BUTTON_MAIN, timeout=10)
