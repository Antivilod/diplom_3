from pages.order_numbers import number
import time
from pages.base_page import BasePage
from locators.locators import MainPageLocators
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC


class ConstructorPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def click_personal_account(self):
        self.safe_click(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)

    def click_constructor(self):
        self.safe_click(MainPageLocators.CONSTRUCTOR_BUTTON)

    def click_order_feed(self):
        self.safe_click(MainPageLocators.ORDER_FEED_BUTTON)

    def click_ingredient(self):
        self.safe_click(MainPageLocators.BUN_INGREDIENT)

    def close_popup(self):
        self.safe_click(MainPageLocators.POPUP_CLOSE_BUTTON)

    def is_ingredient_popup_displayed(self):
        return self.is_element_visible(MainPageLocators.INGREDIENT_DETAILS_POPUP)

    def drag_ingredient_to_constructor(self):
        ingredient = self.find_element(MainPageLocators.BUN_INGREDIENT)
        target = self.find_element(MainPageLocators.CONSTRUCTOR_AREA)
        actions = ActionChains(self.driver)
        actions.click_and_hold(ingredient).move_to_element(target).release().perform()
        # Небольшая задержка, чтобы обновился счётчик и стала доступна кнопка заказа
        time.sleep(1)

    def get_ingredient_counter(self, ingredient_locator=MainPageLocators.BUN_INGREDIENT):
        ingredient = self.find_element(ingredient_locator)
        counter = ingredient.find_element(*MainPageLocators.INGREDIENT_COUNTER)
        return int(counter.text) if counter.text else 0

    def click_order_button(self):
        # Убедимся, что кнопка кликабельна
        self.wait.until(EC.element_to_be_clickable(MainPageLocators.ORDER_BUTTON))
        self.safe_click(MainPageLocators.ORDER_BUTTON)

    def get_order_number_from_modal(self):
        return self.get_text(MainPageLocators.ORDER_NUMBER_IN_MODAL)

    def wait_for_order_number(self):
        return self.wait.until(
            lambda driver: next((value for element in driver.find_elements(
                *MainPageLocators.ORDER_NUMBER_IN_MODAL
            ) if element.is_displayed() and (value := number(element.text))), False),
            message="После оформления не появился ненулевой номер заказа",
        )
