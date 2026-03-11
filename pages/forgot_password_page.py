from pages.base_page import BasePage
from locators.locators import ForgotPasswordPageLocators


class ForgotPasswordPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def enter_email(self, email):
        self.send_keys(ForgotPasswordPageLocators.EMAIL_INPUT, email)

    def click_recover_button(self):
        self.safe_click(ForgotPasswordPageLocators.RECOVER_BUTTON)

    def click_show_hide_button(self):
        self.safe_click(ForgotPasswordPageLocators.SHOW_HIDE_BUTTON)

    def is_recover_button_displayed(self):
        return self.is_element_visible(ForgotPasswordPageLocators.RECOVER_BUTTON)

    def is_password_field_active(self):
        return self.is_element_visible(ForgotPasswordPageLocators.PASSWORD_FIELD_ACTIVE)

    def is_code_input_displayed(self):
        return self.is_element_visible(ForgotPasswordPageLocators.CODE_INPUT)

    def fill_reset_form(self, code, new_password):
        self.send_keys(ForgotPasswordPageLocators.CODE_INPUT, code)
        self.send_keys(ForgotPasswordPageLocators.NEW_PASSWORD_INPUT, new_password)
        self.safe_click(ForgotPasswordPageLocators.SAVE_BUTTON)