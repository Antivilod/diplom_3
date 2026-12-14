from pages.base_page import BasePage
from locators.locators import LoginPageLocators


class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def enter_email(self, email):
        self.send_keys(LoginPageLocators.EMAIL_INPUT, email)

    def enter_password(self, password):
        self.send_keys(LoginPageLocators.PASSWORD_INPUT, password)

    def click_login_button(self):
        self.safe_click(LoginPageLocators.LOGIN_BUTTON)

    def login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login_button()

    def click_register_link(self):
        self.safe_click(LoginPageLocators.REGISTER_LINK)

    def click_forgot_password_link(self):
        self.safe_click(LoginPageLocators.FORGOT_PASSWORD_LINK)

    def is_login_button_displayed(self):
        return self.is_element_visible(LoginPageLocators.LOGIN_BUTTON)