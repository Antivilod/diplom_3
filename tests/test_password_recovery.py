import allure
from pages.forgot_password_page import ForgotPasswordPage
from locators.locators import ForgotPasswordPageLocators  # добавить этот импорт
from data import URL_FORGOT_PASSWORD


@allure.epic("Stellar Burgers UI")
@allure.feature("Восстановление пароля")
class TestPasswordRecovery:

    @allure.title("Переход на страницу восстановления пароля")
    def test_navigation_to_forgot_password(self, browser):
        browser.get(URL_FORGOT_PASSWORD)
        page = ForgotPasswordPage(browser)
        assert page.is_recover_button_displayed(), "Кнопка восстановления не отображается"

    @allure.title("Ввод почты и клик по кнопке Восстановить")
    def test_submit_email(self, browser):
        browser.get(URL_FORGOT_PASSWORD)
        page = ForgotPasswordPage(browser)
        page.enter_email("test@example.com")
        page.click_recover_button()
        # Проверяем, что произошёл переход на страницу сброса пароля
        assert "reset-password" in browser.current_url, "Переход на страницу сброса не произошёл"

    @allure.title("Клик по кнопке показать/скрыть пароль делает поле активным")
    def test_show_hide_password(self, browser):
        browser.get(URL_FORGOT_PASSWORD)
        page = ForgotPasswordPage(browser)
        page.enter_email("test@example.com")
        page.click_recover_button()
        # Дожидаемся поля нового пароля
        assert page.is_element_visible(ForgotPasswordPageLocators.NEW_PASSWORD_INPUT), "Поле нового пароля не появилось"
        page.click_show_hide_button()
        assert page.is_password_field_active(), "Поле пароля не стало активным"