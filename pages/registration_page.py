from pages.base_page import BasePage
from locators.registration_page_locators import RegistrationPageLocators
from data import URLs


class RegistrationPage(BasePage):
    """Page Object для страницы регистрации"""
    
    # URL
    URL = URLs.REGISTER
    
    locators = RegistrationPageLocators
    
    def open_registration_page(self):
        """Открыть страницу регистрации"""
        self.open(self.URL)
    
    def input_name(self, name):
        """Ввести имя"""
        name_field = self.find_element(self.locators.NAME_INPUT)
        name_field.clear()
        name_field.send_keys(name)
    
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
    
    def click_register_button(self):
        """Нажать кнопку 'Зарегистрироваться'"""
        self.click_element(self.locators.REGISTER_BUTTON)
    
    def register_user(self, name, email, password):
        """Выполнить регистрацию пользователя"""
        self.input_name(name)
        self.input_email(email)
        self.input_password(password)
        self.click_register_button()
    
    def wait_for_url_contains(self, text, timeout=10):
        """Дождаться, пока URL будет содержать указанный текст"""
        self.get_wait(timeout).until(lambda driver: text in driver.current_url)
