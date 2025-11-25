"""
Вспомогательные функции для тестов
"""
import os
import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def take_screenshot(driver, name="screenshot"):
    """
    Делает скриншот текущего состояния браузера и прикрепляет к Allure-отчету
    
    Args:
        driver: WebDriver instance
        name: Название скриншота
    """
    screenshot = driver.get_screenshot_as_png()
    allure.attach(
        screenshot,
        name=name,
        attachment_type=allure.attachment_type.PNG
    )
