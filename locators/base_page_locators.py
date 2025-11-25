"""
Локаторы для BasePage
"""
from selenium.webdriver.common.by import By


class BasePageLocators:
    """Общие локаторы, используемые на разных страницах"""
    
    # Модальные окна
    MODAL_OVERLAY = (By.CSS_SELECTOR, "div[class*='Modal_modal_overlay']")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//section[contains(@class, 'Modal')]//button[@type='button']")
