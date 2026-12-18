import pytest

from locators.main_page_locators import MainPageLocators


ORDER_CASES = [
    pytest.param(
        MainPageLocators.ORDER_BUTTON_TOP,
        {
            "first_name": "Мужик",
            "last_name": "Мужиковый",
            "address": "Улица Пушкина, Дом Колотушкина, 10",
            "station": "Сокольники",
            "phone": "+79261234567",
        },
        {
            "delivery_date": "30.12.2026",
            "rent_period": "двое суток",
            "color": "black",
            "comment": "Пожалуйста привези самокат по-братски",
        },
        id="top",
    ),
    pytest.param(
        MainPageLocators.ORDER_BUTTON_BOTTOM,
        {
            "first_name": "Женщина",
            "last_name": "Красивая",
            "address": "Улица Пушкина, Дом Колотушкина, 12",
            "station": "Комсомольская",
            "phone": "89261234568",
        },
        {
            "delivery_date": "01.03.2027",
            "rent_period": "семеро суток",
            "color": "grey",
            "comment": "Самокат нужен вовремя и надолго!",
        },
        id="bottom",
    ),
]