"""
Локаторы для страницы 'Лента Заказов' (FeedPage)
"""
from selenium.webdriver.common.by import By


class FeedPageLocators:
    """Локаторы страницы 'Лента Заказов'"""
    
    # Локаторы заголовков и счетчиков
    PAGE_TITLE = (By.XPATH, "//h1[text()='Лента заказов']")
    TOTAL_ORDERS_COUNTER = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p[contains(@class, 'OrderFeed_number')]")
    TODAY_ORDERS_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p[contains(@class, 'OrderFeed_number')]")
    
    # Локаторы для раздела "В работе"
    IN_PROGRESS_SECTION = (By.XPATH, "//p[text()='В работе:']")
    IN_PROGRESS_ORDERS = (By.XPATH, "//p[text()='В работе:']/parent::div//li")
    
    # Локаторы для заказов
    ORDER_CARD = (By.CSS_SELECTOR, "li[class*='OrderHistory_listItem']")
    ORDER_NUMBER = (By.CSS_SELECTOR, "p[class*='text_type_digits-default']")
