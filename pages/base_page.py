import allure

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self, url):
        self.driver.get(url)

    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def enter_text(self, locator, text):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.send_keys(text)

    def get_text(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text

    def click_and_switch_to_new_tab(self, locator):
        old_windows = self.driver.window_handles
        self.click(locator)

        self.wait.until(EC.new_window_is_opened(old_windows))

        for window in self.driver.window_handles:
            if window not in old_windows:
                self.driver.switch_to.window(window)
                break

    def wait_for_url(self, expected_url):
        self.wait.until(EC.url_to_be(expected_url))

    @allure.step("Получить фактический адрес после ожидания перехода")
    def get_url_after_navigation(self, expected_url):
        try:
            self.wait_for_url(expected_url)
        except TimeoutException:
            pass

        return self.driver.current_url