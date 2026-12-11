import allure
import pytest

from locators.main_page_locators import MainPageLocators
from pages.main_page import MainPage


class TestFaq:
    @allure.title("Проверка ответа из FAQ ({param_id})")
    @allure.description("Раскрываем вопрос ({param_id}) и проверяем текст ответа")
    @pytest.mark.parametrize("question_locator, answer_locator, expected", [
        pytest.param(
            MainPageLocators.FAQ_QUESTION_1,
            MainPageLocators.FAQ_ANSWER_1,
            "Сутки — 400 рублей. Оплата курьеру — наличными или картой.",
            id="check_faq_1",
        ),
    pytest.param(
                MainPageLocators.FAQ_QUESTION_2,
                MainPageLocators.FAQ_ANSWER_2,
                "Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим.",
                id="check_faq_2",
            ),
    pytest.param(
                MainPageLocators.FAQ_QUESTION_3,
                MainPageLocators.FAQ_ANSWER_3,
                "Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30.",
                id="check_faq_3",
                ),   
    pytest.param(
                MainPageLocators.FAQ_QUESTION_4,
                MainPageLocators.FAQ_ANSWER_4,
                "Только начиная с завтрашнего дня. Но скоро станем расторопнее.",
                id="check_faq_4",
                ),
    pytest.param(
                MainPageLocators.FAQ_QUESTION_5,
                MainPageLocators.FAQ_ANSWER_5,
                "Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010.",
                id="check_faq_5",
                ),
    pytest.param(
                MainPageLocators.FAQ_QUESTION_6,
                MainPageLocators.FAQ_ANSWER_6,
                "Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится.",
                id="check_faq_6",
                ),
    pytest.param(
                MainPageLocators.FAQ_QUESTION_7,
                MainPageLocators.FAQ_ANSWER_7,
                "Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои.",
                id="check_faq_7",
                ),
    pytest.param(
                MainPageLocators.FAQ_QUESTION_8,
                MainPageLocators.FAQ_ANSWER_8,
                "Да, обязательно. Всем самокатов! И Москве, и Московской области.",
                id="check_faq_8",
                ),
        ],
    )

    def test_faq_answer(self, driver, question_locator, answer_locator, expected):
        
        page = MainPage(driver)
        page.open_question(question_locator)
        actual = page.get_answer_text(answer_locator)

        with allure.step("Сравнение ответа с ожидаемым текстом"):
            assert actual == expected



