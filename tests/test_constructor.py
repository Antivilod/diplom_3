import allure
import time
from pages.constructor_page import ConstructorPage
from data import URL_MAIN, URL_FEED


@allure.epic("Stellar Burgers UI")
@allure.feature("Конструктор")
class TestConstructor:

    @allure.title("Переход по клику на «Конструктор»")
    def test_go_to_constructor(self, browser):
        browser.get(URL_FEED)
        constructor_page = ConstructorPage(browser)
        constructor_page.click_constructor()
        # Ждём, что URL изменился
        time.sleep(1)
        assert browser.current_url == URL_MAIN, "Не перешли на главную"

    @allure.title("Переход по клику на «Лента заказов»")
    def test_go_to_order_feed(self, browser):
        browser.get(URL_MAIN)
        constructor_page = ConstructorPage(browser)
        constructor_page.click_order_feed()
        time.sleep(1)
        assert "feed" in browser.current_url, "Не перешли в ленту заказов"

    @allure.title("Клик на ингредиент открывает всплывающее окно с деталями")
    def test_ingredient_popup(self, browser):
        browser.get(URL_MAIN)
        constructor_page = ConstructorPage(browser)
        constructor_page.click_ingredient()
        assert constructor_page.is_ingredient_popup_displayed(), "Окно с деталями не открылось"

    @allure.title("Всплывающее окно закрывается кликом по крестику")
    def test_close_ingredient_popup(self, browser):
        browser.get(URL_MAIN)
        constructor_page = ConstructorPage(browser)
        constructor_page.click_ingredient()
        assert constructor_page.is_ingredient_popup_displayed(), "Окно не открылось"
        constructor_page.close_popup()
        time.sleep(1)
        assert not constructor_page.is_ingredient_popup_displayed(), "Окно не закрылось"

    @allure.title("При добавлении ингредиента в заказ увеличивается счетчик")
    def test_counter_increases(self, browser):
        browser.get(URL_MAIN)
        constructor_page = ConstructorPage(browser)
        initial_counter = constructor_page.get_ingredient_counter()
        constructor_page.drag_ingredient_to_constructor()
        time.sleep(2)  # ждём обновления счётчика
        new_counter = constructor_page.get_ingredient_counter()
        assert new_counter > initial_counter, "Счетчик не увеличился"

    @allure.title("Залогиненный пользователь может оформить заказ")
    def test_authorized_user_can_order(self, browser, logged_in_user):
        browser.get(URL_MAIN)
        constructor_page = ConstructorPage(browser)
        constructor_page.drag_ingredient_to_constructor()
        constructor_page.click_order_button()
        order_number = constructor_page.get_order_number_from_modal()
        assert order_number.isdigit(), "Номер заказа не отображается"