from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException, NoSuchElementException
from locators.locators import ForgotPasswordPageLocators
from pages.order_numbers import contains_order


class BasePage:
    def wait_for_order(self, locator, expected):
        self.wait.until(
            lambda driver: contains_order(
                (card.text for card in driver.find_elements(*locator)), expected
            ),
            message=f"Заказ #{expected} не найден по {locator}",
        )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)  # увеличил до 15 секунд

    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_element_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def click(self, locator):
        """Обычный клик с ожиданием кликабельности."""
        self.find_element_clickable(locator).click()

    def safe_click(self, locator, overlay_locator=ForgotPasswordPageLocators.MODAL_OVERLAY):
        """
        Безопасный клик: сначала ждёт исчезновения оверлея (если указан),
        затем пробует обычный клик. Если перехвачено исключение – кликает через JS.
        """
        if overlay_locator:
            self.wait_for_element_invisible(overlay_locator)
        try:
            self.click(locator)
        except (ElementClickInterceptedException, TimeoutException):
            self.click_with_js(locator)

    def click_with_js(self, locator):
        """Клик через JavaScript, если элемент перекрыт."""
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].click();", element)

    def send_keys(self, locator, text):
        self.find_element(locator).send_keys(text)

    def get_text(self, locator):
        return self.find_element(locator).text

    def is_element_present(self, locator):
        try:
            self.find_element(locator)
            return True
        except TimeoutException:
            return False

    def is_element_visible(self, locator):
        try:
            return self.wait.until(EC.visibility_of_element_located(locator)).is_displayed()
        except TimeoutException:
            return False

    def wait_for_element_invisible(self, locator):
        """Ожидание исчезновения элемента (например, оверлея)."""
        try:
            self.wait.until(EC.invisibility_of_element_located(locator))
        except TimeoutException:
            pass