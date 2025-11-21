import allure
import pytest
from pages.main_page import MainPage
from pages.feed_page import FeedPage
from data import EXPECTED_URLS


@allure.feature('Основная функциональность')
@allure.story('Навигация')
class TestNavigation:
    """Тесты навигации между страницами"""
    
    @allure.title('Переход по клику на "Конструктор"')
    @allure.description('Проверяем, что клик по ссылке "Конструктор" переводит на главную страницу')
    def test_navigate_to_constructor(self, driver):
        """
        Шаги:
        1. Открыть страницу ленты заказов
        2. Кликнуть на "Конструктор"
        3. Проверить, что URL соответствует главной странице
        """
        with allure.step('Открываем страницу ленты заказов'):
            feed_page = FeedPage(driver)
            feed_page.open_feed_page()
        
        with allure.step('Кликаем на "Конструктор"'):
            main_page = MainPage(driver)
            main_page.click_constructor()
        
        with allure.step('Проверяем, что перешли на главную страницу'):
            current_url = main_page.get_current_url()
            assert current_url == EXPECTED_URLS['main'], \
                f"Ожидаемый URL: {EXPECTED_URLS['main']}, получен: {current_url}"
    
    @allure.title('Переход по клику на "Лента заказов"')
    @allure.description('Проверяем, что клик по ссылке "Лента заказов" переводит на страницу ленты')
    def test_navigate_to_feed(self, driver):
        """
        Шаги:
        1. Открыть главную страницу
        2. Кликнуть на "Лента заказов"
        3. Проверить, что URL соответствует странице ленты заказов
        """
        with allure.step('Открываем главную страницу'):
            main_page = MainPage(driver)
            main_page.open_main_page()
        
        with allure.step('Кликаем на "Лента заказов"'):
            main_page.click_feed()
        
        with allure.step('Проверяем, что перешли на страницу ленты заказов'):
            feed_page = FeedPage(driver)
            current_url = feed_page.get_current_url()
            assert current_url == EXPECTED_URLS['feed'], \
                f"Ожидаемый URL: {EXPECTED_URLS['feed']}, получен: {current_url}"


@allure.feature('Основная функциональность')
@allure.story('Модальное окно ингредиента')
class TestIngredientModal:
    """Тесты модального окна с деталями ингредиента"""
    
    @allure.title('Открытие модального окна при клике на ингредиент')
    @allure.description('Проверяем, что при клике на ингредиент появляется всплывающее окно с деталями')
    def test_ingredient_modal_opens(self, driver):
        """
        Шаги:
        1. Открыть главную страницу
        2. Кликнуть на ингредиент
        3. Проверить, что модальное окно отображается
        """
        with allure.step('Открываем главную страницу'):
            main_page = MainPage(driver)
            main_page.open_main_page()
        
        with allure.step('Кликаем на первый ингредиент'):
            main_page.click_first_ingredient()
        
        with allure.step('Проверяем, что модальное окно отображается'):
            assert main_page.is_modal_visible(), "Модальное окно не появилось после клика на ингредиент"
    
    @allure.title('Закрытие модального окна кликом по крестику')
    @allure.description('Проверяем, что модальное окно закрывается при клике на крестик')
    def test_ingredient_modal_closes(self, driver):
        """
        Шаги:
        1. Открыть главную страницу
        2. Открыть модальное окно (кликнуть на ингредиент)
        3. Кликнуть на крестик
        4. Проверить, что модальное окно закрылось
        """
        with allure.step('Открываем главную страницу'):
            main_page = MainPage(driver)
            main_page.open_main_page()
        
        with allure.step('Открываем модальное окно'):
            main_page.click_first_ingredient()
            assert main_page.is_modal_visible(), "Модальное окно не открылось"
        
        with allure.step('Закрываем модальное окно кликом по крестику'):
            main_page.close_modal()
        
        with allure.step('Проверяем, что модальное окно закрылось'):
            assert main_page.is_modal_closed(), "Модальное окно не закрылось после клика на крестик"


@allure.feature('Основная функциональность')
@allure.story('Счетчик ингредиентов')
class TestIngredientCounter:
    """Тесты счетчика ингредиентов в конструкторе"""
    
    @allure.title('Увеличение счетчика при добавлении ингредиента в заказ')
    @allure.description('Проверяем, что при добавлении ингредиента в заказ его счетчик увеличивается')
    def test_ingredient_counter_increases(self, driver):
        """
        Шаги:
        1. Открыть главную страницу
        2. Получить текущее значение счетчика ингредиента
        3. Перетащить ингредиент в конструктор
        4. Проверить, что счетчик увеличился
        
        Примечание: Этот тест может требовать доработки в зависимости от
        реализации drag-and-drop на сайте
        """
        with allure.step('Открываем главную страницу'):
            main_page = MainPage(driver)
            main_page.open_main_page()
        
        with allure.step('Получаем начальное значение счетчика'):
            initial_count = main_page.get_ingredient_counter_value(ingredient_index=2)
        
        with allure.step('Перетаскиваем ингредиент в конструктор'):
            main_page.drag_ingredient_to_constructor(ingredient_index=2)
        
        with allure.step('Проверяем, что счетчик увеличился'):
            new_count = main_page.get_ingredient_counter_value(ingredient_index=2)
            assert new_count > initial_count, \
                f"Счетчик не увеличился. Было: {initial_count}, стало: {new_count}"
