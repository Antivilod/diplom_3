import allure
from pages.profile_page import ProfilePage
from pages.constructor_page import ConstructorPage


@allure.epic("Stellar Burgers UI")
@allure.feature("Личный кабинет")
class TestProfile:

    @allure.title("Переход по клику на «Личный кабинет»")
    def test_go_to_profile(self, browser, logged_in_user):
        constructor_page = ConstructorPage(browser)
        constructor_page.click_personal_account()
        profile_page = ProfilePage(browser)
        # Ждём появления ссылки профиля
        assert profile_page.is_profile_link_displayed(), "Не удалось перейти в личный кабинет"

    @allure.title("Переход в раздел «История заказов»")
    def test_go_to_order_history(self, browser, logged_in_user):
        constructor_page = ConstructorPage(browser)
        constructor_page.click_personal_account()
        profile_page = ProfilePage(browser)
        profile_page.click_order_history()
        assert "order-history" in browser.current_url, "Не перешли в историю заказов"

    @allure.title("Выход из аккаунта")
    def test_logout(self, browser, logged_in_user):
        constructor_page = ConstructorPage(browser)
        constructor_page.click_personal_account()
        profile_page = ProfilePage(browser)
        profile_page.click_logout()
        # Проверим, что вернулись на страницу логина (по наличию кнопки входа)
        from pages.login_page import LoginPage
        login_page = LoginPage(browser)
        assert login_page.is_login_button_displayed(), "Не вышли из аккаунта"