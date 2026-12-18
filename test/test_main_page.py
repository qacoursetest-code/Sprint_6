import allure
import pytest

from data_for_cases.faq_cases_data import FAQ_CASES
from pages.main_page import MainPage


class TestFaq:
    @allure.title("Проверка ответа из FAQ ({param_id})")
    @allure.description("Раскрываем вопрос и сравниваем ответ с ожидаемым текстом.")
    @pytest.mark.parametrize("question_locator, answer_locator, expected", FAQ_CASES)
    def test_faq_answer(self, driver, question_locator, answer_locator, expected):
        page = MainPage(driver)
        page.open_question(question_locator)
        actual = page.get_answer_text(answer_locator)

        with allure.step("Сравнить ответ с ожидаемым текстом"):
            assert actual == expected