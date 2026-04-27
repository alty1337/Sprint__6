from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def open_page(self, url):
        self.driver.get(url)

    def wait_for_visibility(self, locator):
        return self.wait.until(expected_conditions.visibility_of_element_located(locator))

    def wait_for_url_contains(self, text):
        self.wait.until(expected_conditions.url_contains(text))

    def click(self, locator):
        self.wait_for_visibility(locator).click()

    def click_if_present(self, locator):
        elements = self.driver.find_elements(*locator)
        if len(elements) > 0:
            elements[0].click()

    def click_from_elements(self, locator, index):
        self.wait_for_visibility(locator)
        self.driver.find_elements(*locator)[index].click()

    def fill_input(self, locator, text):
        self.wait_for_visibility(locator).send_keys(text)

    def press_enter(self, locator):
        self.wait_for_visibility(locator).send_keys(Keys.ENTER)

    def scroll_to_element(self, locator):
        element = self.wait_for_visibility(locator)
        element.location_once_scrolled_into_view

    def scroll_page_to_bottom(self, locator):
        self.wait_for_visibility(locator).send_keys(Keys.END)

    def get_text(self, locator):
        return self.wait_for_visibility(locator).text

    def get_current_url(self):
        return self.driver.current_url

    def switch_to_new_window(self):
        self.wait.until(expected_conditions.number_of_windows_to_be(2))
        self.driver.switch_to.window(self.driver.window_handles[1])

    def choose_option_by_text(self, locator, text):
        self.wait_for_visibility(locator)
        options = self.driver.find_elements(*locator)
        for option in options:
            if option.text == text:
                option.click()
                break
