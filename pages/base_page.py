from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.base_page_locators import BasePageLocators


class BasePage:
    """Базовый класс для всех Page Object классов"""
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    def open(self, url):
        """Открыть страницу"""
        self.driver.get(url)
    
    def find_element(self, locator):
        """Найти элемент с ожиданием его появления"""
        return self.wait.until(EC.presence_of_element_located(locator))
    
    def find_elements(self, locator):
        """Найти все элементы с заданным локатором"""
        return self.wait.until(EC.presence_of_all_elements_located(locator))
    
    def click_element(self, locator, wait_for_overlay=True):
        """Кликнуть по элементу с ожиданием его кликабельности"""
        # Ждём кликабельности элемента
        element = self.wait.until(EC.element_to_be_clickable(locator))
        
        # Для Firefox: ждём исчезновения overlay перед кликом
        if wait_for_overlay:
            overlay_locator = BasePageLocators.MODAL_OVERLAY
            try:
                # Ждём, пока все overlay исчезнут
                def no_overlays(driver):
                    overlays = driver.find_elements(*overlay_locator)
                    if not overlays:
                        return True
                    for overlay in overlays:
                        try:
                            if overlay.is_displayed():
                                return False
                        except:
                            pass
                    return True
                
                WebDriverWait(self.driver, 3).until(no_overlays)
            except:
                # Если overlay не исчез за 3 секунды, всё равно пробуем кликнуть
                pass
        
        # Пробуем обычный клик
        try:
            element.click()
        except Exception:
            # Если не сработал - используем JavaScript
            self.driver.execute_script("arguments[0].click();", element)
    
    def get_text(self, locator):
        """Получить текст элемента"""
        return self.find_element(locator).text
    
    def is_element_visible(self, locator, timeout=10):
        """Проверить, виден ли элемент"""
        try:
            wait = WebDriverWait(self.driver, timeout)
            wait.until(EC.visibility_of_element_located(locator))
            return True
        except:
            return False
    
    def is_element_invisible(self, locator, timeout=10):
        """Проверить, что элемент невидим или отсутствует"""
        try:
            wait = WebDriverWait(self.driver, timeout)
            wait.until(EC.invisibility_of_element_located(locator))
            return True
        except:
            return False
    
    def get_element_attribute(self, locator, attribute):
        """Получить значение атрибута элемента"""
        return self.find_element(locator).get_attribute(attribute)
    
    def wait_for_url_change(self, old_url, timeout=10):
        """
        Ждет изменения URL
        
        Args:
            old_url: Старый URL
            timeout: Время ожидания в секундах
        
        Returns:
            bool: True если URL изменился, False если вышло время ожидания
        """
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: d.current_url != old_url
            )
            return True
        except:
            return False
    
    def wait_for_url_contains(self, url_part, timeout=10):
        """
        Ждет, пока URL не будет содержать указанную часть
        
        Args:
            url_part: Часть URL для проверки
            timeout: Время ожидания в секундах
        
        Returns:
            bool: True если URL содержит часть, False если вышло время ожидания
        """
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: url_part in d.current_url
            )
            return True
        except:
            return False
    
    def scroll_to_element(self, element):
        """
        Прокручивает страницу к элементу
        
        Args:
            element: WebElement для прокрутки
        """
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    def get_wait(self, timeout=10):
        """Получить WebDriverWait с нужным таймаутом"""
        return WebDriverWait(self.driver, timeout)

    def wait_until(self, condition, timeout=10):
        """Условное ожидание с возможностью указать таймаут"""
        return self.get_wait(timeout).until(condition)

    def execute_script(self, script, *args):
        """Выполнить JavaScript с аргументами"""
        return self.driver.execute_script(script, *args)

    def get_capabilities(self):
        """Получить capabilities браузера"""
        return getattr(self.driver, "capabilities", {}) or {}

    def is_firefox(self):
        """Проверить, что тест запущен во Firefox"""
        return "firefox" in self.get_capabilities().get("browserName", "").lower()

    def get_action_chains(self):
        """Получить ActionChains, связанные с текущим драйвером"""
        from selenium.webdriver import ActionChains
        return ActionChains(self.driver)

    def get_current_url(self):
        """Вернуть текущий URL"""
        return self.driver.current_url
