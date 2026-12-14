from pages.base_page import BasePage
from locators.locators import ProfilePageLocators


class ProfilePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def click_order_history(self):
        self.safe_click(ProfilePageLocators.ORDER_HISTORY_LINK)

    def click_logout(self):
        self.safe_click(ProfilePageLocators.LOGOUT_BUTTON)

    def is_profile_link_displayed(self):
        return self.is_element_visible(ProfilePageLocators.PROFILE_LINK)

    def get_order_history_count(self):
        elements = self.driver.find_elements(*ProfilePageLocators.ORDER_IN_HISTORY)
        return len(elements)