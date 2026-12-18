from selenium.webdriver.common.by import By


class MainPageLocators:

    COOKIES = (
        By.ID,
        "rcc-confirm-button"
        )

    FAQ_QUESTION_1 = (
        By.ID,
        "accordion__heading-0"
        )
    FAQ_ANSWER_1 = (
        By.XPATH,
        "//p[text()='Сутки — 400 рублей. Оплата курьеру — наличными или картой.']"
        )

    FAQ_QUESTION_2 = (
        By.ID,
        "accordion__heading-1"
        )
    FAQ_ANSWER_2 = (
        By.XPATH,
        "//p[text()='Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим.']"
        )
    
    FAQ_QUESTION_3 = (
        By.ID,
        "accordion__heading-2"
        )
    FAQ_ANSWER_3 = (
        By.XPATH,
        "//p[text()='Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30.']"
        )

    FAQ_QUESTION_4 = (
        By.ID,
        "accordion__heading-3"
        )
    FAQ_ANSWER_4 = (
        By.XPATH,
        "//p[text()='Только начиная с завтрашнего дня. Но скоро станем расторопнее.']"
        )

    FAQ_QUESTION_5 = (
        By.ID,
        "accordion__heading-4"
        )
    FAQ_ANSWER_5 = (
        By.XPATH,
        "//p[text()='Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010.']"
        )
    
    FAQ_QUESTION_6 = (
        By.ID,
        "accordion__heading-5"
        )
    FAQ_ANSWER_6 = (
        By.XPATH,
        "//p[text()='Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится.']"
        )

    FAQ_QUESTION_7 = (
        By.ID,
        "accordion__heading-6"
        )
    FAQ_ANSWER_7 = (
        By.XPATH,
        "//p[text()='Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои.']"
        )
    
    FAQ_QUESTION_8 = (
        By.ID,
        "accordion__heading-7"
        )
    FAQ_ANSWER_8 = (
        By.XPATH,
        "//p[text()='Да, обязательно. Всем самокатов! И Москве, и Московской области.']"
        )

    ORDER_BUTTON_TOP = (
        By.XPATH,
        "//div[starts-with(@class, 'Header_Nav__')]//button[normalize-space(.)='Заказать']",
        )
    
    ORDER_BUTTON_BOTTOM = (
        By.XPATH,
        "//div[starts-with(@class, 'Home_FinishButton__')]//button[normalize-space(.)='Заказать']",
        )
    