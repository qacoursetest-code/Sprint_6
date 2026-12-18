import allure

from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage


class OrderPage(BasePage):
    @allure.step("Заполнить данные получателя")
    def fill_customer(self, first_name, last_name, address, station, phone):
        self.enter_text(OrderPageLocators.FIRST_NAME, first_name)
        self.enter_text(OrderPageLocators.LAST_NAME, last_name)
        self.enter_text(OrderPageLocators.ADDRESS, address)
        self.enter_text(OrderPageLocators.METRO, station)
        self.click(OrderPageLocators.metro_option(station))
        self.enter_text(OrderPageLocators.PHONE, phone)

    @allure.step("Перейти к настройкам аренды")
    def click_next(self):
        self.click(OrderPageLocators.NEXT_BUTTON)

    @allure.step("Заполнить параметры аренды")
    def arrange_rental(self, delivery_date, rent_period, color, comment):
        self.enter_text(OrderPageLocators.DELIVERY_DATE, delivery_date)
        self.click(OrderPageLocators.ORDER_HEADER)
        self.click(OrderPageLocators.RENT_PERIOD)
        self.click(OrderPageLocators.rent_option(rent_period))
        self.click(OrderPageLocators.color_option(color))
        self.enter_text(OrderPageLocators.COMMENT, comment)

    @allure.step("Подтвердить заказ")
    def confirm_order(self):
        self.click(OrderPageLocators.SUBMIT_ORDER)
        self.click(OrderPageLocators.CONFIRM_ORDER)

    @allure.step("Получить текст окна с результатом заказа")
    def get_success_title(self):
        return self.get_text(OrderPageLocators.SUCCESS_TITLE)