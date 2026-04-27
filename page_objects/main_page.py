import allure
from selenium.webdriver.common.by import By

from page_objects.base_page import BasePage
from urls import DZEN_URL_PART, MAIN_PAGE_URL


class MainPage(BasePage):
    cookie_button = [By.CSS_SELECTOR, "button.App_CookieButton__3cvqF"]
    top_order_button = [By.XPATH, "(//button[text()='Заказать'])[1]"]
    bottom_order_button = [By.XPATH, "(//button[text()='Заказать'])[2]"]
    scooter_logo = [By.CSS_SELECTOR, "a.Header_LogoScooter__3lsAR"]
    yandex_logo = [By.CSS_SELECTOR, "a.Header_LogoYandex__3TSOI"]
    page_body = [By.TAG_NAME, "body"]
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

    @allure.step("Открываем главную страницу")
    def open(self):
        self.open_page(MAIN_PAGE_URL)

    @allure.step("Принимаем куки")
    def accept_cookies(self):
        self.click_if_present(self.cookie_button)

    @allure.step("Нажимаем на вопрос")
    def click_question(self, question_index):
        self.scroll_to_element(self.faq_questions[question_index])
        self.press_enter(self.faq_questions[question_index])

    @allure.step("Получаем текст ответа")
    def get_answer_text(self, question_index):
        return self.get_text(self.faq_answers[question_index])

    @allure.step("Нажимаем кнопку Заказать")
    def click_order_button(self, button_index):
        if button_index == 0:
            self.click(self.top_order_button)
        else:
            self.scroll_page_to_bottom(self.page_body)
            self.click(self.bottom_order_button)

    @allure.step("Нажимаем на логотип Самоката")
    def click_scooter_logo(self):
        self.click(self.scooter_logo)

    @allure.step("Нажимаем на логотип Яндекса")
    def click_yandex_logo(self):
        self.click(self.yandex_logo)

    @allure.step("Ждем открытие главной страницы")
    def wait_for_open_main_page(self):
        self.wait_for_url_contains(MAIN_PAGE_URL)

    @allure.step("Ждем открытие Дзена")
    def wait_for_open_dzen_page(self):
        self.wait_for_url_contains(DZEN_URL_PART)
