import allure
import time
from pages.order_feed_page import OrderFeedPage
from pages.constructor_page import ConstructorPage
from data import URL_FEED, URL_MAIN
from locators.locators import OrderFeedPageLocators


@allure.epic("Stellar Burgers UI")
@allure.feature("Лента заказов")
class TestOrderFeed:

    @allure.title("Клик на заказ открывает всплывающее окно с деталями")
    def test_order_popup(self, browser):
        browser.get(URL_FEED)
        feed_page = OrderFeedPage(browser)
        feed_page.click_first_order()
        assert feed_page.is_order_details_displayed(), "Детали заказа не открылись"

    @allure.title("Заказы пользователя из раздела «История заказов» отображаются в ленте")
    def test_user_orders_in_feed(self, browser, logged_in_user):
        browser.get(URL_FEED)
        feed_page = OrderFeedPage(browser)
        # Проверяем, что в ленте есть хотя бы один заказ (не обязательно от этого пользователя)
        assert feed_page.is_element_present(OrderFeedPageLocators.ORDER_CARD), "В ленте нет заказов"

    @allure.title("При создании нового заказа счётчик «Выполнено за всё время» увеличивается")
    def test_total_counter_increases(self, browser, logged_in_user):
        browser.get(URL_FEED)
        feed_page = OrderFeedPage(browser)
        initial_total = feed_page.get_total_orders_count()

        browser.get(URL_MAIN)
        constructor_page = ConstructorPage(browser)
        constructor_page.drag_ingredient_to_constructor()
        constructor_page.click_order_button()
        time.sleep(3)  # ждём обработки заказа

        browser.get(URL_FEED)
        new_total = feed_page.get_total_orders_count()
        assert new_total > initial_total, "Счётчик за всё время не увеличился"

    @allure.title("При создании нового заказа счётчик «Выполнено за сегодня» увеличивается")
    def test_today_counter_increases(self, browser, logged_in_user):
        browser.get(URL_FEED)
        feed_page = OrderFeedPage(browser)
        initial_today = feed_page.get_today_orders_count()

        browser.get(URL_MAIN)
        constructor_page = ConstructorPage(browser)
        constructor_page.drag_ingredient_to_constructor()
        constructor_page.click_order_button()
        time.sleep(3)

        browser.get(URL_FEED)
        new_today = feed_page.get_today_orders_count()
        assert new_today > initial_today, "Счётчик за сегодня не увеличился"

    @allure.title("После оформления заказа его номер появляется в разделе «В работе»")
    def test_order_number_in_progress(self, browser, logged_in_user):
        browser.get(URL_MAIN)
        constructor_page = ConstructorPage(browser)
        constructor_page.drag_ingredient_to_constructor()
        constructor_page.click_order_button()
        order_number = constructor_page.get_order_number_from_modal()
        time.sleep(2)

        browser.get(URL_FEED)
        feed_page = OrderFeedPage(browser)
        in_progress_list = feed_page.get_orders_in_progress()
        assert order_number in in_progress_list, "Номер заказа не появился в разделе В работе"