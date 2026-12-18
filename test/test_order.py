import allure
import pytest

from data_for_cases.order_cases_data import ORDER_CASES
from pages.main_page import MainPage
from pages.order_page import OrderPage


class TestOrder:
    @allure.title("Оформление заказа самоката ({param_id})")
    @allure.description("Заполняем оба экрана и проверяем сообщение об оформлении заказа.")
    @pytest.mark.parametrize("order_button, customer, rental", ORDER_CASES)
    def test_order(self, driver, order_button, customer, rental):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        expected = "Заказ оформлен"

        main_page.open_order(order_button)
        order_page.fill_customer(**customer)
        order_page.click_next()
        order_page.arrange_rental(**rental)
        order_page.confirm_order()
        actual = order_page.get_success_title()

        with allure.step("Проверить сообщение об успешном оформлении"):
            assert expected in actual