from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class FeedPage(BasePage):
    """Page Object для страницы 'Лента Заказов'"""
    
    # URL
    URL = "https://stellarburgers.education-services.ru/feed"
    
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
    
    def open_feed_page(self):
        """Открыть страницу ленты заказов"""
        self.open(self.URL)
    
    def is_feed_page_loaded(self):
        """Проверить, что страница ленты заказов загружена"""
        return self.is_element_visible(self.PAGE_TITLE)
    
    def get_total_orders_count(self):
        """Получить значение счетчика 'Выполнено за всё время'"""
        text = self.get_text(self.TOTAL_ORDERS_COUNTER)
        # Убираем пробелы и преобразуем в число
        return int(text.replace(' ', '').replace('\u00A0', ''))
    
    def get_today_orders_count(self):
        """Получить значение счетчика 'Выполнено за сегодня'"""
        text = self.get_text(self.TODAY_ORDERS_COUNTER)
        return int(text.replace(' ', '').replace('\u00A0', ''))
    
    def get_in_progress_orders(self):
        """Получить список номеров заказов в работе"""
        try:
            orders = self.find_elements(self.IN_PROGRESS_ORDERS)
            return [order.text for order in orders]
        except:
            return []
    
    def is_order_in_progress(self, order_number):
        """Проверить, есть ли заказ с указанным номером в разделе 'В работе'"""
        in_progress_orders = self.get_in_progress_orders()
        # order_number может быть строкой типа "12345" или с символом #
        order_str = str(order_number).replace('#', '').strip()
        return any(order_str in order.replace('#', '').strip() for order in in_progress_orders)
    
    def get_current_url(self):
        """Получить текущий URL"""
        return self.driver.current_url
