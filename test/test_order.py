import allure
import pytest

from locators.main_page_locators import MainPageLocators
from pages.main_page import MainPage
from pages.order_page import OrderPage


class TestOrder:
    @allure.title("Оформление заказа самоката ({param_id})")
    @allure.description("Открываем форму заказа Самоката, заполняем оба экрана, проверяем успешное оформление")
    @pytest.mark.parametrize(
        "order_button, first_name, last_name, address, station, phone, " 
        "delivery_date, rent_period, color, comment",
        [
            pytest.param(
                MainPageLocators.ORDER_BUTTON_TOP,
                "Мужик", "Мужиковый", "Улица Пушкина, Дом Колотушкина, 10", "Сокольники", "+79261234567",
                "30.12.2026", "двое суток", "black", "Пожалуйста привези самокат по-братски",
                id="top",
            ),
            pytest.param(
                MainPageLocators.ORDER_BUTTON_BOTTOM,
                "Женщина", "Красивая", "Улица Пушкина, Дом Колотушкина, 12", "Комсомольская", "89261234568",
                "01.03.2027", "семеро суток", "grey", "Самокат нужен вовремя и надолго!",
                id="bottom",
            ),
        ],
    )

    def test_order(self, driver, order_button, first_name, last_name, address, station, phone,
                   delivery_date, rent_period, color, comment):

        main_page = MainPage(driver)
        main_page.open_order(order_button)

        order_page = OrderPage(driver)
        order_page.fill_customer(first_name, last_name, address, station, phone)
        order_page.click_next()

        with allure.step("Проверить заголовок второго экрана"):
            assert order_page.get_order_title() == "Про аренду"

        order_page.arrange_rental(delivery_date, rent_period, color, comment)
        order_page.confirm_order()

        with allure.step("Проверка оформления заказа"):
            assert "Заказ оформлен" in order_page.get_success_title()

