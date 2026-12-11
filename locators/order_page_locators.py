from selenium.webdriver.common.by import By


class OrderPageLocators:

    ORDER_HEADER = (
        By.XPATH, 
        "//div[starts-with(@class, 'Order_Header__')]"
        )

    FIRST_NAME = (
        By.CSS_SELECTOR,
        "input[placeholder='* Имя']"
        )
    LAST_NAME = (
        By.CSS_SELECTOR, 
        "input[placeholder='* Фамилия']"
        )
    ADDRESS = (
        By.CSS_SELECTOR, 
        "input[placeholder='* Адрес: куда привезти заказ']"
        )
    METRO = (
        By.CSS_SELECTOR, 
        "input[placeholder='* Станция метро']"
        )
    PHONE = (By.CSS_SELECTOR, 
             "input[placeholder='* Телефон: на него позвонит курьер']"
        )

    NEXT_BUTTON = (
        By.XPATH, 
        "//button[normalize-space(.)='Далее']"
        )

    @staticmethod
    def metro_option(station):
        return (By.XPATH, f"//button[contains(@class, 'select-search__option') and normalize-space(.)='{station}']")


    DELIVERY_DATE = (
        By.CSS_SELECTOR, 
        "input[placeholder='* Когда привезти самокат']"
        )
    RENT_PERIOD = (
        By.CSS_SELECTOR, 
        ".Dropdown-control"
        )
    COMMENT = (
        By.CSS_SELECTOR, 
        "input[placeholder='Комментарий для курьера']"
        )
    SUBMIT_ORDER = (
        By.XPATH, 
        "//div[starts-with(@class, 'Order_Buttons__')]//button[normalize-space(.)='Заказать']"
        )
    CONFIRM_ORDER = (
        By.XPATH, 
        "//div[starts-with(@class, 'Order_Buttons__')]//button[normalize-space(.)='Да']"
        )
    SUCCESS_TITLE = (
        By.XPATH, 
        "//div[starts-with(@class, 'Order_ModalHeader__')]"
        )

    @staticmethod
    def rent_option(period):
        return (By.XPATH, f"//div[contains(@class, 'Dropdown-option') and normalize-space(.)='{period}']")

    @staticmethod
    def color_option(color):
        return (By.CSS_SELECTOR, f"label[for='{color}']")

    

