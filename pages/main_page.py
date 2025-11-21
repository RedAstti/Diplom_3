from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage


class MainPage(BasePage):
    """Page Object для главной страницы - конструктора бургеров"""

    # URL
    URL = "https://stellarburgers.education-services.ru/"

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
    ORDER_NUMBER_TEXT = (By.XPATH,
                         "//h2[contains(text(), 'идентификатор заказа')]/parent::div//p[contains(@class, 'text_type_digits-large')]")
    MODAL_OVERLAY = (By.CSS_SELECTOR, "div[class*='Modal_modal_overlay']")
    ORDER_MODAL_CLOSE = (By.XPATH, "//section[contains(@class, 'Modal')]//button[@type='button']")

    def open_main_page(self):
        """Открыть главную страницу"""
        self.open(self.URL)

    def click_constructor(self):
        """Кликнуть на 'Конструктор'"""
        self.click_element(self.CONSTRUCTOR_LINK)

    def click_feed(self):
        """Кликнуть на 'Лента Заказов'"""
        self.click_element(self.FEED_LINK)

    def click_first_ingredient(self):
        """Кликнуть на первый ингредиент"""
        self.click_element(self.FIRST_INGREDIENT)

    def is_modal_visible(self):
        """Проверить, видно ли модальное окно"""
        return self.is_element_visible(self.MODAL_WINDOW, timeout=10)

    def close_modal(self):
        """Закрыть модальное окно, ожидая исчезновения overlay"""
        # Ждём, пока overlay исчезнет (либо станет невидимым, либо исчезнет из DOM)
        try:
            self.wait.until(EC.invisibility_of_element_located(self.MODAL_OVERLAY))
        except:
            # Если overlay не исчезает, пробуем ждать по-другому
            WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable(self.ORDER_MODAL_CLOSE)
            )

        # Теперь кликаем по кнопке закрытия
        self.click_element(self.ORDER_MODAL_CLOSE)

    def is_modal_closed(self):
        """Проверить, что модальное окно закрыто"""
        return self.is_element_invisible(self.MODAL_WINDOW, timeout=10)

    def get_ingredient_counter_value(self, ingredient_index=1):
        """Получить значение счетчика ингредиента"""
        locator = (By.XPATH, f"(//p[contains(@class, 'counter_counter__num')])[{ingredient_index}]")
        try:
            return int(self.get_text(locator))
        except:
            return 0

    def drag_ingredient_to_constructor(self, ingredient_index=1):
        """
        Перетащить ингредиент в конструктор.
        Использует разные методы для Chrome и Firefox.
        """
        from selenium.webdriver import ActionChains

        is_firefox = 'firefox' in self.driver.capabilities.get('browserName', '').lower()

        ingredient_locator = (By.XPATH, f"(//a[contains(@class, 'BurgerIngredient')])[{ingredient_index}]")
        ingredient = self.find_element(ingredient_locator)
        constructor = self.find_element(self.CONSTRUCTOR_AREA)

        if is_firefox:
            # Для Firefox используем JavaScript drag and drop
            self.driver.execute_script("""
                const ingredient = arguments[0];
                const constructor = arguments[1];

                // Создаём events
                const dragStartEvent = new DragEvent('dragstart', {
                    bubbles: true,
                    cancelable: true,
                    view: window,
                    dataTransfer: new DataTransfer()
                });

                const dragOverEvent = new DragEvent('dragover', {
                    bubbles: true,
                    cancelable: true,
                    view: window,
                    dataTransfer: new DataTransfer()
                });

                const dropEvent = new DragEvent('drop', {
                    bubbles: true,
                    cancelable: true,
                    view: window,
                    dataTransfer: new DataTransfer()
                });

                // Эмулируем drag and drop
                ingredient.dispatchEvent(dragStartEvent);
                constructor.dispatchEvent(dragOverEvent);
                constructor.dispatchEvent(dropEvent);
            """, ingredient, constructor)
        else:
            # Для Chrome используем ActionChains (как было)
            actions = ActionChains(self.driver)
            actions.click_and_hold(ingredient).pause(0.5)
            actions.move_to_element(constructor).pause(0.5)
            actions.release().perform()

    def get_current_url(self):
        """Получить текущий URL"""
        return self.driver.current_url

    def create_order(self):
        """
        Создать заказ: перетащить булку и начинку, нажать кнопку заказа
        Возвращает номер заказа
        """
        # Перетаскиваем булку (индекс 1)
        self.drag_ingredient_to_constructor(ingredient_index=1)

        # Перетаскиваем начинку (индекс 4)
        self.drag_ingredient_to_constructor(ingredient_index=4)

        # Ждём, пока кнопка станет кликабельной
        self.wait.until(EC.element_to_be_clickable(self.ORDER_BUTTON))

        # Ждём, пока все overlay исчезнут (если они есть)
        def no_overlays_blocking(driver):
            overlays = driver.find_elements(*self.MODAL_OVERLAY)
            if not overlays:
                return True
            # Проверяем, что все overlay либо невидимы, либо не перекрывают кнопку
            for overlay in overlays:
                try:
                    if overlay.is_displayed():
                        return False
                except:
                    # Stale element - отлично, удаляется
                    pass
            return True

        self.wait.until(no_overlays_blocking)

        # Теперь кликаем по кнопке
        try:
            button = self.find_element(self.ORDER_BUTTON)
            button.click()
        except Exception:
            # Если обычный клик не сработал, используем JavaScript
            button = self.find_element(self.ORDER_BUTTON)
            self.driver.execute_script("arguments[0].click();", button)

        # Ждём появления номера заказа (до 30 секунд)
        order_number_locator = (By.XPATH,
                                "//p[text()='идентификатор заказа']/preceding-sibling::*[contains(@class, 'text') and contains(@class, 'digits')]")

        long_wait = WebDriverWait(self.driver, 30)

        # Кастомное условие ожидания - номер не должен быть "9999"
        def wait_for_real_order_number(driver):
            element = driver.find_element(*order_number_locator)
            order_number = element.text.strip()
            if order_number and order_number != "9999":
                return order_number
            return False

        order_number = long_wait.until(wait_for_real_order_number)

        # Закрываем модальное окно с заказом, ожидая исчезновения overlay
        self.close_modal()

        return order_number

    def get_order_number(self):
        """Получить номер заказа из модального окна"""
        order_number_locator = (
        By.XPATH, "//p[text()='идентификатор заказа']/preceding-sibling::*[contains(@class, 'digits')]")
        return self.get_text(order_number_locator)