from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class RegistrationPage(BasePage):
    """Page Object для страницы регистрации"""
    
    # URL
    URL = "https://stellarburgers.education-services.ru/register"
    
    # Локаторы формы регистрации
    NAME_INPUT = (By.XPATH, "//label[text()='Имя']/following-sibling::input")
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    PASSWORD_INPUT = (By.XPATH, "//input[@type='password']")
    REGISTER_BUTTON = (By.XPATH, "//button[contains(text(), 'Зарегистрироваться')]")
    
    # Ссылка "Войти"
    LOGIN_LINK = (By.XPATH, "//a[contains(text(), 'Войти')]")
    
    # Сообщение об ошибке
    PASSWORD_ERROR = (By.XPATH, "//p[contains(text(), 'Некорректный пароль')]")
    
    def open_registration_page(self):
        """Открыть страницу регистрации"""
        self.open(self.URL)
    
    def input_name(self, name):
        """Ввести имя"""
        name_field = self.find_element(self.NAME_INPUT)
        name_field.clear()
        name_field.send_keys(name)
    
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
    
    def click_register_button(self):
        """Нажать кнопку 'Зарегистрироваться'"""
        self.click_element(self.REGISTER_BUTTON)
    
    def register_user(self, name, email, password):
        """Выполнить регистрацию пользователя"""
        self.input_name(name)
        self.input_email(email)
        self.input_password(password)
        self.click_register_button()
    
    def wait_for_url_contains(self, text, timeout=10):
        """Дождаться, пока URL будет содержать указанный текст"""
        from selenium.webdriver.support.ui import WebDriverWait
        WebDriverWait(self.driver, timeout).until(
            lambda driver: text in driver.current_url
        )
