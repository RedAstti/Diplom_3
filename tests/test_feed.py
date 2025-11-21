import allure
import pytest
from selenium import webdriver

from data import BASE_URL
from pages.main_page import MainPage
from pages.feed_page import FeedPage


@allure.feature('Лента заказов')
@allure.story('Счетчики заказов')
class TestOrderCounters:
    """Тесты счетчиков в ленте заказов"""
    
    @allure.title('Увеличение счетчика "Выполнено за всё время" при создании заказа')
    @allure.description('Проверяем, что счетчик "Выполнено за всё время" увеличивается после создания нового заказа')
    def test_total_orders_counter_increases(self, driver, authorized_user):
        """
        Шаги:
        1. Открыть страницу ленты заказов
        2. Запомнить текущее значение счетчика "Выполнено за всё время"
        3. Создать новый заказ
        4. Вернуться на страницу ленты заказов
        5. Проверить, что счетчик увеличился
        
        Примечание: authorized_user - фикстура, которая создает и авторизует пользователя
        """
        with allure.step('Открываем страницу ленты заказов'):
            feed_page = FeedPage(driver)
            feed_page.open_feed_page()

        with allure.step('Запоминаем текущее значение счетчика'):
            initial_count = feed_page.get_total_orders_count()
        
        with allure.step('Создаем заказ'):
            main_page = MainPage(driver)
            main_page.open_main_page()
            main_page.create_order()
        
        with allure.step('Возвращаемся на страницу ленты заказов'):
            feed_page.open_feed_page()

        with allure.step('Проверяем, что счетчик увеличился'):
            new_count = feed_page.get_total_orders_count()
            assert new_count > initial_count, \
                f"Счетчик не увеличился. Было: {initial_count}, стало: {new_count}"
    
    @allure.title('Увеличение счетчика "Выполнено за сегодня" при создании заказа')
    @allure.description('Проверяем, что счетчик "Выполнено за сегодня" увеличивается после создания нового заказа')
    def test_today_orders_counter_increases(self, driver, authorized_user):
        """
        Шаги:
        1. Открыть страницу ленты заказов
        2. Запомнить текущее значение счетчика "Выполнено за сегодня"
        3. Создать новый заказ
        4. Вернуться на страницу ленты заказов
        5. Проверить, что счетчик увеличился
        """
        with allure.step('Открываем страницу ленты заказов'):
            feed_page = FeedPage(driver)
            feed_page.open_feed_page()
        
        with allure.step('Запоминаем текущее значение счетчика'):
            initial_count = feed_page.get_today_orders_count()
        
        with allure.step('Создаем заказ'):
            main_page = MainPage(driver)
            main_page.open_main_page()
            main_page.create_order()
        
        with allure.step('Возвращаемся на страницу ленты заказов'):
            feed_page.open_feed_page()
        
        with allure.step('Проверяем, что счетчик увеличился'):
            new_count = feed_page.get_today_orders_count()
            assert new_count > initial_count, \
                f"Счетчик не увеличился. Было: {initial_count}, стало: {new_count}"


@allure.feature('Лента заказов')
@allure.story('Статус заказа')
class TestOrderStatus:
    """Тесты статуса заказа в ленте"""
    
    @allure.title('Заказ появляется в разделе "В работе" после оформления')
    @allure.description('Проверяем, что после оформления заказа его номер появляется в разделе "В работе"')
    def test_order_appears_in_progress(self, driver, authorized_user):
        """
        Шаги:
        1. Создать заказ и получить его номер
        2. Перейти на страницу ленты заказов
        3. Проверить, что номер заказа присутствует в разделе "В работе"
        """
        with allure.step('Создаем заказ'):
            main_page = MainPage(driver)
            main_page.open_main_page()
            order_number = main_page.create_order()
        
        with allure.step('Переходим на страницу ленты заказов'):
            feed_page = FeedPage(driver)
            feed_page.open_feed_page()
        
        with allure.step('Проверяем, что заказ в разделе "В работе"'):
            assert feed_page.is_order_in_progress(order_number), \
                f"Заказ {order_number} не найден в разделе 'В работе'"
