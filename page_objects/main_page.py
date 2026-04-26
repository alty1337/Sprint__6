import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from urls import BASE_URL


class MainPage:
    cookie_button = [By.CSS_SELECTOR, "button.App_CookieButton__3cvqF"]
    top_order_button = [By.XPATH, "(//button[text()='Заказать'])[1]"]
    bottom_order_button = [By.XPATH, "(//button[text()='Заказать'])[2]"]
    scooter_logo = [By.CSS_SELECTOR, "a.Header_LogoScooter__3lsAR"]
    yandex_logo = [By.CSS_SELECTOR, "a.Header_LogoYandex__3TSOI"]
    faq_questions = [
        [By.ID, "accordion__heading-0"],
        [By.ID, "accordion__heading-1"],
        [By.ID, "accordion__heading-2"],
        [By.ID, "accordion__heading-3"],
        [By.ID, "accordion__heading-4"],
        [By.ID, "accordion__heading-5"],
        [By.ID, "accordion__heading-6"],
        [By.ID, "accordion__heading-7"],
    ]
    faq_answers = [
        [By.ID, "accordion__panel-0"],
        [By.ID, "accordion__panel-1"],
        [By.ID, "accordion__panel-2"],
        [By.ID, "accordion__panel-3"],
        [By.ID, "accordion__panel-4"],
        [By.ID, "accordion__panel-5"],
        [By.ID, "accordion__panel-6"],
        [By.ID, "accordion__panel-7"],
    ]

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    @allure.step("Открываем главную страницу")
    def open(self):
        self.driver.get(BASE_URL)

    @allure.step("Принимаем куки")
    def accept_cookies(self):
        buttons = self.driver.find_elements(*self.cookie_button)
        if len(buttons) > 0:
            buttons[0].click()

    @allure.step("Нажимаем на вопрос")
    def click_question(self, question_index):
        question = self.wait.until(expected_conditions.visibility_of_element_located(self.faq_questions[question_index]))
        question.location_once_scrolled_into_view
        question.send_keys(Keys.ENTER)

    @allure.step("Получаем текст ответа")
    def get_answer_text(self, question_index):
        answer = self.wait.until(expected_conditions.visibility_of_element_located(self.faq_answers[question_index]))
        return answer.text

    @allure.step("Нажимаем кнопку Заказать")
    def click_order_button(self, button_index):
        if button_index == 0:
            self.wait.until(
                expected_conditions.visibility_of_element_located(
                    self.top_order_button)).click()
        else:
            self.driver.find_element(By.TAG_NAME, "body").send_keys(Keys.END)
            self.wait.until(expected_conditions.visibility_of_element_located(self.bottom_order_button)).click()

    @allure.step("Нажимаем на логотип Самоката")
    def click_scooter_logo(self):
        self.wait.until(expected_conditions.visibility_of_element_located(self.scooter_logo)).click()

    @allure.step("Нажимаем на логотип Яндекса")
    def click_yandex_logo(self):
        self.wait.until(expected_conditions.visibility_of_element_located(self.yandex_logo)).click()

    @allure.step("Переключаемся на новую вкладку")
    def switch_to_new_window(self):
        self.wait.until(expected_conditions.number_of_windows_to_be(2))
        self.driver.switch_to.window(self.driver.window_handles[1])
