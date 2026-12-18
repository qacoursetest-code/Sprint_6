import allure

from constants import DZEN_HOME_URL, SAMOKAT_HOME_URL, SAMOKAT_ORDER_URL
from pages.header_all_pages import Header
from pages.order_page import OrderPage


class TestHeader:
    @allure.title("Логотип Самоката возвращает на главную страницу")
    @allure.description("Открываем форму заказа и возвращаемся на главную по логотипу.")
    def test_samokat_logo_open_home_page(self, driver):
        order_page = OrderPage(driver)
        header = Header(driver)
        expected = SAMOKAT_HOME_URL

        with allure.step("Открыть форму заказа"):
            order_page.open(SAMOKAT_ORDER_URL)
            order_page.wait_for_url(SAMOKAT_ORDER_URL)

        header.click_samokat_logo()
        actual = header.get_url_after_navigation(expected)

        with allure.step("Сравнить адрес главной страницы с ожидаемым"):
            assert actual == expected

    @allure.title("Логотип Яндекса открывает Дзен в новой вкладке")
    @allure.description("Проверяем адрес новой вкладки после клика по логотипу Яндекса.")
    def test_yandex_logo_open_dzen_in_new_tab(self, driver):
        header = Header(driver)
        expected = DZEN_HOME_URL

        header.click_yandex_logo_and_switch_to_new_tab()
        actual = header.get_url_after_navigation(expected)

        with allure.step("Сравнить адрес новой вкладки с ожидаемым"):
            assert actual == expected