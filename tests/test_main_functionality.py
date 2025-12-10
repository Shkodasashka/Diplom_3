import allure
import pytest
from pages.auth_page import AuthPage
from pages.main_page import MainPage
from pages.list_of_order_page import ListOfOrderPage
from locators.main_page_locators import MainPageLocators
from locators.list_of_order_page_locators import ListOfOrderPageLocators


class TestMainFunctionality:
    @allure.title('Проверка перехода на главную страницу при клике на кнопку "Конструктор" в шапке сервиса')
    @allure.description('Проверка перехода со страницы авторизации на главную страницу при клике на кнопку "Конструктор" в шапке сервиса')
    def test_click_on_constructor_button(self, driver):
        auth_page = AuthPage(driver)
        auth_page.open_auth_page()
        auth_page.wait_load_of_auth_page()
        auth_page.wait_header_of_auth_page()
        auth_page.click_on_constructor_button_in_header()
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.wait_load_of_main_page()
        assert main_page.wait_header_of_main_page()

    @allure.title('Проверка перехода в раздел "Лента заказов" при клике на кнопке "Лента заказов" в шапке сервиса')
    @allure.description('Проверка перехода с главной страницы на страницу с лентой заказов при клике на кнопку "Лента заказов" в шапке сервиса')
    def test_click_on_list_of_order_button(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.wait_load_of_main_page()
        main_page.wait_header_of_main_page()
        main_page.click_on_list_of_order_in_header()
        list_of_order_page = ListOfOrderPage(driver)
        list_of_order_page.open_list_of_order_page()
        list_of_order_page.wait_load_of_list_of_order_page()
        assert list_of_order_page.wait_header_of_list_of_order_page()
