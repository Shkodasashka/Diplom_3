import allure
import pytest
from pages.auth_page import AuthPage
from pages.main_page import MainPage
from pages.list_of_order_page import ListOfOrderPage


class TestListOfOrder:
    @allure.title('Проверка увеличения счётчика "Выполнено за всё время" при оформлении заказа')
    @allure.description('Проверка увеличения счётчика "Выполнено за всё время" на странице "Лента заказов" после оформления заказа')
    def test_rise_counter_order_of_all_time_after_order(self, login_user):
        main_page = MainPage(login_user)
        main_page.wait_load_of_main_page()
        main_page.wait_header_of_main_page()
        main_page.click_on_list_of_order_in_header()
        order_page = ListOfOrderPage(login_user)
        order_page.wait_load_of_list_of_order_page()
        order_page.wait_header_of_list_of_order_page()
        number_of_all_time_after_order = order_page.get_number_of_counter_all_time_order()
        order_page.click_on_constructor_button_in_header()
        main_page.wait_load_of_main_page()
        main_page.wait_header_of_main_page()
        main_page.move_bun_on_basket()
        main_page.move_sauce_on_basket()
        main_page.click_on_order_button()
        main_page.close_order_success_modal()
        main_page.wait_load_of_main_page()
        main_page.click_on_list_of_order_in_header()
        order_page.wait_load_of_list_of_order_page()
        order_page.wait_header_of_list_of_order_page()
        order_page.wait_number_of_order_in_work()
        number_of_all_time_after_order_after_order = order_page.get_number_of_counter_all_time_order()
        assert number_of_all_time_after_order_after_order > number_of_all_time_after_order

    @allure.title('Проверка увеличения счётчика "Выполнено за сегодня" при оформлении заказа')
    @allure.description('Проверка увеличения счётчика "Выполнено за сегодня" на странице "Лента заказов" после оформления заказа')
    def test_rise_counter_order_of_today_time_after_order(self, login_user):
        main_page = MainPage(login_user)
        main_page.wait_load_of_main_page()
        main_page.wait_header_of_main_page()
        main_page.click_on_list_of_order_in_header()
        order_page = ListOfOrderPage(login_user)
        order_page.wait_load_of_list_of_order_page()
        order_page.wait_header_of_list_of_order_page()
        number_of_today_time_after_order = order_page.get_number_of_counter_today_time_order()
        order_page.click_on_constructor_button_in_header()
        main_page.wait_load_of_main_page()
        main_page.wait_header_of_main_page()
        main_page.move_bun_on_basket()
        main_page.move_sauce_on_basket()
        main_page.click_on_order_button()
        main_page.close_order_success_modal()
        main_page.wait_load_of_main_page()
        main_page.click_on_list_of_order_in_header()
        order_page.wait_load_of_list_of_order_page()
        order_page.wait_header_of_list_of_order_page()
        order_page.wait_number_of_order_in_work()
        number_of_today_time_after_order_after_order = order_page.get_number_of_counter_today_time_order()
        assert number_of_today_time_after_order_after_order > number_of_today_time_after_order

    @allure.title('Проверка появления номера заказа в разделе «В работе» после его оформления')
    @allure.description('Проверка появления номера заказа в разделе «В работе» после его оформления')
    def test_apears_number_of_order_in_work_section_after_order(self, login_user):
        main_page = MainPage(login_user)
        main_page.wait_load_of_main_page()
        main_page.wait_header_of_main_page()
        main_page.move_bun_on_basket()
        main_page.move_sauce_on_basket()
        main_page.click_on_order_button()
        number_of_order_in_modal_window = main_page.get_number_of_order_in_modal_window()
        main_page.close_order_success_modal()
        main_page.wait_load_of_main_page()
        main_page.click_on_list_of_order_in_header()
        order_page = ListOfOrderPage(login_user)
        order_page.wait_load_of_list_of_order_page()
        order_page.wait_header_of_list_of_order_page()
        number_of_order_in_list_of_order = order_page.get_number_of_order_in_work()
        assert number_of_order_in_modal_window == number_of_order_in_list_of_order
