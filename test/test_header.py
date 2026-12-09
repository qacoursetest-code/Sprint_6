import allure
import pytest

from selenium.common.exceptions import TimeoutException

from locators.main_page_locators import MainPageLocators
from pages.header_all_pages import Header
from pages.main_page import MainPage
from pages.order_page import OrderPage


class TestHeader:
    @allure.title("Логотип Самоката возвращает на главную страницу")
    @allure.description("Открываем форму заказа и возвращаемся на главную по логотипу Самоката.")
    def test_samokat_logo_open_home_page(self, driver):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        header = Header(driver)

        main_page.open_order(MainPageLocators.ORDER_BUTTON_TOP)

        with allure.step("Убедиться, что открылась форма заказа"):
            assert order_page.get_order_title() == "Для кого самокат"

        header.click_samokat_logo()
        header.wait_for_url("https://qa-scooter.education-services.ru/")

    @allure.title("Логотип Яндекса открывает Дзен в новой вкладке")
    @allure.description("Проверяем адрес новой вкладки после клика по логотипу Яндекса.")
    def test_yandex_logo_open_dzen_in_new_tab(self, driver):
        header = Header(driver)
        expected = "https://dzen.ru/"

        header.click_yandex_logo_and_switch_to_new_tab()
        actual = header.get_url_after_redirect(expected)

        with allure.step("Сравнить адрес новой вкладки с ожидаемым"):
            assert actual == expected

