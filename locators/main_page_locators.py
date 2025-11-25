"""
Локаторы для главной страницы (MainPage)
"""
from selenium.webdriver.common.by import By


class MainPageLocators:
    """Локаторы главной страницы - конструктора бургеров"""
    
    # Локаторы навигации
    CONSTRUCTOR_LINK = (By.XPATH, "//p[text()='Конструктор']")
    FEED_LINK = (By.XPATH, "//p[text()='Лента Заказов']")
    ACCOUNT_LINK = (By.XPATH, "//p[text()='Личный Кабинет']")
    
    # Локаторы разделов конструктора
    BUNS_SECTION = (By.XPATH, "//span[text()='Булки']")
    SAUCES_SECTION = (By.XPATH, "//span[text()='Соусы']")
    FILLINGS_SECTION = (By.XPATH, "//span[text()='Начинки']")
    
    # Локаторы ингредиентов
    INGREDIENT_ITEM = (By.CSS_SELECTOR, "a[class*='BurgerIngredient']")
    FIRST_INGREDIENT = (By.XPATH, "(//a[contains(@class, 'BurgerIngredient')])[1]")
    
    # Локаторы модального окна с деталями ингредиента
    MODAL_WINDOW = (By.XPATH, "//h2[text()='Детали ингредиента']")
    MODAL_TITLE = (By.XPATH, "//h2[text()='Детали ингредиента']")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//section[contains(@class, 'Modal')]//button[@type='button']")
    MODAL_INGREDIENT_NAME = (By.XPATH, "//h2[text()='Детали ингредиента']/following-sibling::p")
    
    # Локаторы конструктора и счетчиков
    CONSTRUCTOR_AREA = (By.CSS_SELECTOR, "section[class*='BurgerConstructor']")
    INGREDIENT_COUNTER = (By.CSS_SELECTOR, "p[class*='counter_counter__num']")
    
    # Локаторы для оформления заказа
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    ORDER_NUMBER_MODAL = (By.XPATH, "//h2[contains(text(), 'идентификатор заказа')]")
    ORDER_NUMBER_TEXT = (By.XPATH, "//p[text()='идентификатор заказа']/preceding-sibling::*[contains(@class, 'text') and contains(@class, 'digits')]")
    MODAL_OVERLAY = (By.CSS_SELECTOR, "div[class*='Modal_modal_overlay']")
    ORDER_MODAL_CLOSE = (By.XPATH, "//section[contains(@class, 'Modal')]//button[@type='button']")
