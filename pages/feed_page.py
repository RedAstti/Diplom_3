from pages.base_page import BasePage
from locators.feed_page_locators import FeedPageLocators
from data import URLs


class FeedPage(BasePage):
    """Page Object для страницы 'Лента Заказов'"""
    
    # URL
    URL = URLs.FEED
    
    locators = FeedPageLocators
    
    def open_feed_page(self):
        """Открыть страницу ленты заказов"""
        self.open(self.URL)
    
    def is_feed_page_loaded(self):
        """Проверить, что страница ленты заказов загружена"""
        return self.is_element_visible(self.locators.PAGE_TITLE)
    
    def get_total_orders_count(self):
        """Получить значение счетчика 'Выполнено за всё время'"""
        text = self.get_text(self.locators.TOTAL_ORDERS_COUNTER)
        # Убираем пробелы и преобразуем в число
        return int(text.replace(' ', '').replace('\u00A0', ''))
    
    def get_today_orders_count(self):
        """Получить значение счетчика 'Выполнено за сегодня'"""
        text = self.get_text(self.locators.TODAY_ORDERS_COUNTER)
        return int(text.replace(' ', '').replace('\u00A0', ''))
    
    def get_in_progress_orders(self):
        """Получить список номеров заказов в работе"""
        try:
            orders = self.find_elements(self.locators.IN_PROGRESS_ORDERS)
            return [order.text for order in orders]
        except:
            return []
    
    def is_order_in_progress(self, order_number):
        """Проверить, есть ли заказ с указанным номером в разделе 'В работе'"""
        in_progress_orders = self.get_in_progress_orders()
        # order_number может быть строкой типа "12345" или с символом #
        order_str = str(order_number).replace('#', '').strip()
        return any(order_str in order.replace('#', '').strip() for order in in_progress_orders)
    
