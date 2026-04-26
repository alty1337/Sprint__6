import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class OrderPage:
    step_inputs = [By.CSS_SELECTOR, "input.Input_Input__1iN_Z.Input_Responsible__1jDKN"]
    metro_input = [By.CSS_SELECTOR, "input.select-search__input"]
    metro_options = [By.CSS_SELECTOR, "button.select-search__option"]
    next_buttons = [By.CSS_SELECTOR, "button.Button_Button__ra12g.Button_Middle__1CSJM",]
    rent_period_dropdown = [By.CSS_SELECTOR, "div.Dropdown-control"]
    rent_period_options = [By.CSS_SELECTOR, "div.Dropdown-option"]
    color_options = [By.CSS_SELECTOR, "label.Checkbox_Label__3wxSf"]
    confirm_modal = [By.CSS_SELECTOR, "div.Order_Modal__YZ-d3"]
    modal_buttons = [By.CSS_SELECTOR,"div.Order_Modal__YZ-d3 button.Button_Button__ra12g.Button_Middle__1CSJM",]
    modal_header = [By.CSS_SELECTOR, "div.Order_ModalHeader__3FDaJ"]

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    @allure.step("Ждем открытия страницы заказа")
    def wait_for_open_order_page(self):
        self.wait.until(expected_conditions.visibility_of_element_located(self.metro_input))
    @allure.step("Заполняем данные пользователя")
    def fill_customer_data(self, first_name, last_name, address, metro_station, phone):
        inputs = self.driver.find_elements(*self.step_inputs)
        inputs[0].send_keys(first_name)
        inputs[1].send_keys(last_name)
        inputs[2].send_keys(address)

        metro = self.driver.find_element(*self.metro_input)
        metro.click()
        metro.send_keys(metro_station)

        self.wait.until(expected_conditions.visibility_of_element_located(self.metro_options))
        metro_options = self.driver.find_elements(*self.metro_options)
        for option in metro_options:
            if option.text == metro_station:
                option.click()
                break

        inputs = self.driver.find_elements(*self.step_inputs)
        inputs[3].send_keys(phone)

    @allure.step("Нажимаем кнопку Далее")
    def click_next_button(self):
        self.driver.find_elements(*self.next_buttons)[0].click()
        self.wait.until(expected_conditions.visibility_of_element_located(self.rent_period_dropdown))

    @allure.step("Заполняем данные аренды")
    def fill_rent_data(self, delivery_date, rent_period_index, color_index, comment):
        inputs = self.driver.find_elements(*self.step_inputs)
        inputs[0].send_keys(delivery_date)
        inputs[0].send_keys(Keys.ENTER)

        self.driver.find_element(*self.rent_period_dropdown).click()
        self.driver.find_elements(*self.rent_period_options)[rent_period_index].click()
        self.driver.find_elements(*self.color_options)[color_index].click()
        inputs = self.driver.find_elements(*self.step_inputs)
        inputs[1].send_keys(comment)

    @allure.step("Нажимаем кнопку Заказать")
    def click_create_order_button(self):
        self.driver.find_elements(*self.next_buttons)[1].click()
        self.wait.until(expected_conditions.visibility_of_element_located(self.confirm_modal))

    @allure.step("Подтверждаем заказ")
    def click_confirm_button(self):
        self.driver.find_elements(*self.modal_buttons)[1].click()

    @allure.step("Получаем текст об успешном заказе")
    def get_success_text(self):
        success_text = self.wait.until(expected_conditions.visibility_of_element_located(self.modal_header))
        return success_text.text
