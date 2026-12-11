import allure

from locators.header_locators import HeaderLocators
from pages.base_page import BasePage


class Header(BasePage):
    @allure.step("Нажать на логотип Самоката")
    def click_samokat_logo(self):
        self.click(HeaderLocators.SAMOKAT_LOGO)

    @allure.step("Нажать на логотип Яндекса и переключиться на новую вкладку")
    def click_yandex_logo_and_switch_to_new_tab(self):
        self.click_and_switch_to_new_tab(HeaderLocators.YANDEX_LOGO)