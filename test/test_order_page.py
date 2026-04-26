import allure
import pytest

from data import ORDER_DATA
from page_objects.main_page import MainPage
from page_objects.order_page import OrderPage


class TestOrderPage:
    @allure.title("Создание заказа самоката")
    @allure.description("Заполняем форму и проверяем успешное создание заказа")
    @pytest.mark.parametrize(
        "button_index, first_name, last_name, address, metro_station, phone, delivery_date, rent_period_index, color_index, comment",
        ORDER_DATA,
    )
    def test_create_order(
        self,
        driver,
        button_index,
        first_name,
        last_name,
        address,
        metro_station,
        phone,
        delivery_date,
        rent_period_index,
        color_index,
        comment,
    ):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        main_page.open()
        main_page.accept_cookies()
        main_page.click_order_button(button_index)
        order_page.wait_for_open_order_page()
        order_page.fill_customer_data(first_name, last_name, address, metro_station, phone)
        order_page.click_next_button()
        order_page.fill_rent_data(delivery_date, rent_period_index, color_index, comment)
        order_page.click_create_order_button()
        order_page.click_confirm_button()

        actual_text = order_page.get_success_text()

        assert "Заказ оформлен" in actual_text
