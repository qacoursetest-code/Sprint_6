import allure

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from locators.order_page_locators import OrderPageLocators


class OrderPage:
    def __init__(self, driver):
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Получить заголовок формы заказа")
    def get_order_title(self):
        title = self.wait.until(
            EC.visibility_of_element_located(OrderPageLocators.ORDER_HEADER)
        )
        return title.text

    @allure.step("Заполнить данные получателя")
    def fill_customer(self, first_name, last_name, address, station, phone):
        self.wait.until(EC.visibility_of_element_located(OrderPageLocators.FIRST_NAME)).send_keys(first_name)
        self.wait.until(EC.visibility_of_element_located(OrderPageLocators.LAST_NAME)).send_keys(last_name)
        self.wait.until(EC.visibility_of_element_located(OrderPageLocators.ADDRESS)).send_keys(address)
        self.wait.until(EC.visibility_of_element_located(OrderPageLocators.METRO)).send_keys(station)
        self.wait.until(EC.element_to_be_clickable(OrderPageLocators.metro_option(station))).click()
        self.wait.until(EC.visibility_of_element_located(OrderPageLocators.PHONE)).send_keys(phone)

    @allure.step("Перейти к настройкам аренды")
    def click_next(self):
        self.wait.until(EC.element_to_be_clickable(OrderPageLocators.NEXT_BUTTON)).click()


    @allure.step("Заполнить параметры аренды")
    def arrange_rental(self, delivery_date, rent_period, color, comment):
        date_field = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.DELIVERY_DATE))
        date_field.send_keys(delivery_date)
        order_title = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.ORDER_HEADER))
        order_title.click()

        period_dropdown = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.RENT_PERIOD))
        period_dropdown.click()

        period_option = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.rent_option(rent_period)))
        period_option.click()

        color_label = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.color_option(color)))
        color_label.click()

        comment_field = self.wait.until(EC.visibility_of_element_located(OrderPageLocators.COMMENT))
        comment_field.send_keys(comment)

    @allure.step("Подтвердить заказ")
    def confirm_order(self):
        submit_button = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.SUBMIT_ORDER))
        submit_button.click()

        confirm_button = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.CONFIRM_ORDER))
        confirm_button.click()

    @allure.step("Получить заголовок окна с результатом заказа")
    def get_success_title(self):
        title = self.wait.until(EC.visibility_of_element_located(OrderPageLocators.SUCCESS_TITLE))
        return title.text