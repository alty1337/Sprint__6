import allure
import pytest
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from data import FAQ_DATA
from page_objects.main_page import MainPage
from page_objects.order_page import OrderPage
from urls import BASE_URL, DZEN_URL_PART


class TestMainPage:
    @allure.title("Проверка ответа в блоке Вопросы о важном")
    @allure.description("Нажимаем на вопрос и проверяем текст ответа")
    @pytest.mark.parametrize("question_index, answer_text", FAQ_DATA)
    def test_questions_open_answers(self, driver, question_index, answer_text):
        main_page = MainPage(driver)

        main_page.open()
        main_page.accept_cookies()
        main_page.click_question(question_index)

        actual_answer = main_page.get_answer_text(question_index)

        assert answer_text in actual_answer

    @allure.title("Переход на главную страницу по логотипу Самоката")
    @allure.description("Нажимаем на логотип Самоката и проверяем URL")
    def test_click_scooter_logo_opens_main_page(self, driver):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        main_page.open()
        main_page.accept_cookies()
        main_page.click_order_button(0)
        order_page.wait_for_open_order_page()
        main_page.click_scooter_logo()

        assert driver.current_url == BASE_URL

    @allure.title("Переход на Дзен по логотипу Яндекса")
    @allure.description("Нажимаем на логотип Яндекса и проверяем URL")
    def test_click_yandex_logo_opens_dzen(self, driver):
        main_page = MainPage(driver)
        wait = WebDriverWait(driver, 20)

        main_page.open()
        main_page.accept_cookies()
        main_page.click_yandex_logo()
        main_page.switch_to_new_window()
        wait.until(expected_conditions.url_contains(DZEN_URL_PART))

        assert DZEN_URL_PART in driver.current_url
