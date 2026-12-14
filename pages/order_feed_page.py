from pages.base_page import BasePage
from locators.locators import OrderFeedPageLocators, MainPageLocators


class OrderFeedPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def click_first_order(self):
        self.safe_click(OrderFeedPageLocators.ORDER_CARD)

    def is_order_details_displayed(self):
        return self.is_element_visible(OrderFeedPageLocators.ORDER_DETAILS_POPUP)

    def get_total_orders_count(self):
        text = self.get_text(OrderFeedPageLocators.COUNTER_TOTAL)
        return int(text) if text.isdigit() else 0

    def get_today_orders_count(self):
        text = self.get_text(OrderFeedPageLocators.COUNTER_TODAY)
        return int(text) if text.isdigit() else 0

    def get_orders_in_progress(self):
        elements = self.driver.find_elements(*OrderFeedPageLocators.ORDERS_IN_PROGRESS)
        return [el.text for el in elements if el.text]

    def close_popup(self):
        self.safe_click(MainPageLocators.POPUP_CLOSE_BUTTON)