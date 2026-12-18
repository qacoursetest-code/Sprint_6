import allure

from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):
    @allure.step("Подтвердить использование куки")
    def accept_cookies(self):
        self.click(MainPageLocators.COOKIES)

    @allure.step("Раскрыть вопрос в FAQ")
    def open_question(self, question_locator):
        self.click(question_locator)

    @allure.step("Получить текст открытого ответа")
    def get_answer_text(self, answer_locator):
        return self.get_text(answer_locator)

    @allure.step("Открыть форму заказа")
    def open_order(self, button_locator):
        self.click(button_locator)