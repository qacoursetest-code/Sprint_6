import allure

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from locators.main_page_locators import MainPageLocators


class MainPage:
    def __init__(self, driver):
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Подтверждение куки")
    def accept_cookies(self):
        cookie_locator = MainPageLocators.COOKIES
        button = self.wait.until(EC.element_to_be_clickable(cookie_locator))
        button.click()

    @allure.step("Раскрыть вопрос в FAQ")
    def open_question(self, question_locator):
        question = self.wait.until(EC.element_to_be_clickable(question_locator))
        question.click()

    @allure.step("Получить текст открытого ответа")
    def get_answer_text(self, answer_locator):
        answer = self.wait.until(EC.visibility_of_element_located(answer_locator))
        return answer.text

    @allure.step("Открыть форму заказа")
    def open_order(self, button_locator):
        button = self.wait.until(EC.element_to_be_clickable(button_locator))
        button.click()