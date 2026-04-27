import allure
from selenium.webdriver.common.by import By
from page_objects.base_page import BasePage


class OrderPage(BasePage):
    first_name_input = [By.XPATH, "//input[@placeholder='* Имя']"]
    last_name_input = [By.XPATH, "//input[@placeholder='* Фамилия']"]
    address_input = [By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']"]
    metro_input = [By.XPATH, "//input[@placeholder='* Станция метро']"]
    metro_options = [By.CSS_SELECTOR, "button.select-search__option"]
    phone_input = [By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']"]
    next_button = [By.XPATH, "//button[text()='Далее']"]
    delivery_date_input = [By.XPATH, "//input[@placeholder='* Когда привезти самокат']"]
    rent_period_dropdown = [By.XPATH, "//div[text()='* Срок аренды']"]
    rent_period_options = [By.CSS_SELECTOR, "div.Dropdown-option"]
    color_options = [By.CSS_SELECTOR, "label.Checkbox_Label__3wxSf"]
    comment_input = [By.XPATH, "//input[@placeholder='Комментарий для курьера']"]
    create_order_button = [By.XPATH, "(//button[text()='Заказать'])[2]"]
    confirm_modal = [By.CSS_SELECTOR, "div.Order_Modal__YZ-d3"]
    confirm_button = [By.XPATH, "//button[text()='Да']"]
    modal_header = [By.CSS_SELECTOR, "div.Order_ModalHeader__3FDaJ"]

    @allure.step("Ждем открытия страницы заказа")
    def wait_for_open_order_page(self):
        self.wait_for_visibility(self.metro_input)

    @allure.step("Заполняем данные пользователя")
    def fill_customer_data(self, first_name, last_name, address, metro_station, phone):
        self.fill_input(self.first_name_input, first_name)
        self.fill_input(self.last_name_input, last_name)
        self.fill_input(self.address_input, address)
        self.click(self.metro_input)
        self.fill_input(self.metro_input, metro_station)
        self.choose_option_by_text(self.metro_options, metro_station)
        self.fill_input(self.phone_input, phone)

    @allure.step("Нажимаем кнопку Далее")
    def click_next_button(self):
        self.click(self.next_button)
        self.wait_for_visibility(self.rent_period_dropdown)

    @allure.step("Заполняем данные аренды")
    def fill_rent_data(self, delivery_date, rent_period_index, color_index, comment):
        self.fill_input(self.delivery_date_input, delivery_date)
        self.press_enter(self.delivery_date_input)
        self.click(self.rent_period_dropdown)
        self.click_from_elements(self.rent_period_options, rent_period_index)
        self.click_from_elements(self.color_options, color_index)
        self.fill_input(self.comment_input, comment)

    @allure.step("Нажимаем кнопку Заказать")
    def click_create_order_button(self):
        self.click(self.create_order_button)
        self.wait_for_visibility(self.confirm_modal)

    @allure.step("Подтверждаем заказ")
    def click_confirm_button(self):
        self.click(self.confirm_button)

    @allure.step("Получаем текст об успешном заказе")
    def get_success_text(self):
        return self.get_text(self.modal_header)
