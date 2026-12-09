import allure

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import TimeoutException

from locators.header_locators import HeaderLocators


class Header:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Нажать на логотип Самоката")
    def click_samokat_logo(self):
        logo_samokat = self.wait.until(EC.element_to_be_clickable(HeaderLocators.SAMOKAT_LOGO))
        logo_samokat.click()

    @allure.step("Нажать на логотип Яндекса и переключиться на новую вкладку")
    def click_yandex_logo_and_switch_to_new_tab(self):
        old_windows = self.driver.window_handles

        logo_yandex = self.wait.until(EC.element_to_be_clickable(HeaderLocators.YANDEX_LOGO))
        logo_yandex.click()

        self.wait.until(EC.new_window_is_opened(old_windows))
        for window in self.driver.window_handles:
            if window not in old_windows:
                self.driver.switch_to.window(window)
                break

    @allure.step("Дождаться перехода на ожидаемый адрес")
    def wait_for_url(self, expected_url):
        self.wait.until(EC.url_to_be(expected_url))

    @allure.step("Получить адрес новой вкладки после ожидания редиректа")
    def get_url_after_redirect(self, expected_url):
        try:
            self.wait.until(EC.url_to_be(expected_url))
        except TimeoutException:
            pass

        return self.driver.current_url