from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators
from data import URLs


class LoginPage(BasePage):
    """Page Object для страницы входа"""
    
    # URL
    URL = URLs.LOGIN
    
    locators = LoginPageLocators
    
    def open_login_page(self):
        """Открыть страницу входа"""
        self.open(self.URL)
    
    def input_email(self, email):
        """Ввести email"""
        email_field = self.find_element(self.locators.EMAIL_INPUT)
        email_field.clear()
        email_field.send_keys(email)
    
    def input_password(self, password):
        """Ввести пароль"""
        password_field = self.find_element(self.locators.PASSWORD_INPUT)
        password_field.clear()
        password_field.send_keys(password)
    
    def click_login_button(self):
        """Нажать кнопку 'Войти'"""
        self.click_element(self.locators.LOGIN_BUTTON)

    def login(self, email, password):
        """Выполнить вход в систему с проверкой успешной авторизации"""
        self.input_email(email)
        self.input_password(password)
        self.click_login_button()
        self.wait_for_login_button_invisibility()
    
    def wait_for_account_button_visibility(self):
        """Дождаться появления кнопки 'Личный Кабинет' (признак успешного входа)"""
        self.is_element_visible(self.locators.ACCOUNT_BUTTON, timeout=10)
    
    def wait_for_login_button_invisibility(self):
        """Дождаться исчезновения кнопки 'Войти в аккаунт' (признак успешного входа)"""
        self.is_element_invisible(self.locators.LOGIN_BUTTON_MAIN, timeout=10)
