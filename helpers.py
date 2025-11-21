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


def wait_for_url_change(driver, old_url, timeout=10):
    """
    Ждет изменения URL
    
    Args:
        driver: WebDriver instance
        old_url: Старый URL
        timeout: Время ожидания в секундах
    
    Returns:
        bool: True если URL изменился, False если вышло время ожидания
    """
    try:
        WebDriverWait(driver, timeout).until(
            lambda d: d.current_url != old_url
        )
        return True
    except:
        return False


def wait_for_url_contains(driver, url_part, timeout=10):
    """
    Ждет, пока URL не будет содержать указанную часть
    
    Args:
        driver: WebDriver instance
        url_part: Часть URL для проверки
        timeout: Время ожидания в секундах
    
    Returns:
        bool: True если URL содержит часть, False если вышло время ожидания
    """
    try:
        WebDriverWait(driver, timeout).until(
            lambda d: url_part in d.current_url
        )
        return True
    except:
        return False


def scroll_to_element(driver, element):
    """
    Прокручивает страницу к элементу
    
    Args:
        driver: WebDriver instance
        element: WebElement для прокрутки
    """
    driver.execute_script("arguments[0].scrollIntoView(true);", element)
