import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from pages.registration_page import RegistrationPage
from pages.login_page import LoginPage
from helpers.generators import generate_email, generate_password, generate_name
from data import BASE_URL


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    """Фикстура для Chrome и Firefox браузеров"""
    browser_name = request.param

    try:
        if browser_name == "chrome":
            service = ChromeService(ChromeDriverManager().install())
            browser = webdriver.Chrome(service=service)
        else:  # firefox
            service = FirefoxService(GeckoDriverManager().install())
            browser = webdriver.Firefox(service=service)
    except Exception as e:
        # Если ошибка - пробуем без webdriver-manager
        if browser_name == "chrome":
            browser = webdriver.Chrome()
        else:
            browser = webdriver.Firefox()

    browser.maximize_window()
    browser.implicitly_wait(3)

    yield browser
    browser.quit()


@pytest.fixture
def create_user(driver):
    """
    Фикстура для создания тестового пользователя.
    Регистрирует нового пользователя и возвращает его email и password.
    """
    email = generate_email("kseniaa", "bartoo", "30")
    password = generate_password(8)
    name = generate_name()
    
    reg_page = RegistrationPage(driver)
    reg_page.open_registration_page()
    reg_page.register_user(name, email, password)
    reg_page.wait_for_url_contains("login")
    
    return email, password


@pytest.fixture
def authorized_user(driver):
    """
    Фикстура для создания и авторизации пользователя.
    Создает нового пользователя, авторизует его и возвращает email и password.
    """
    email = generate_email("kseniaa", "bartoo", "30")
    password = generate_password(8)
    name = generate_name()

    # Регистрация
    reg_page = RegistrationPage(driver)
    reg_page.open_registration_page()
    reg_page.register_user(name, email, password)
    reg_page.wait_for_url_contains("login")
    
    # Авторизация
    login_page = LoginPage(driver)
    login_page.login(email, password)
    login_page.wait_for_account_button_visibility()

    return email, password
