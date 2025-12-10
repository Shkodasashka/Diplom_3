import allure
import pytest
from pages.auth_page import AuthPage
from pages.main_page import MainPage
from pages.list_of_order_page import ListOfOrderPage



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

    @allure.title('Проверка появления окна с деталями при клике на ингредиент')
    @allure.description('Проверка открытия всплывающего окна с деталями ингредиента при клике на ингредиент')
    def test_open_window_with_details_of_ingredients_after_click_on_ingredient(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.wait_load_of_main_page()
        main_page.wait_header_of_main_page()
        main_page.click_on_ingredient()
        assert main_page.wait_modal_window_with_ingredient_of_main_page()

    @allure.title('Проверка закрытия всплывающего окна при клике по крестику')
    @allure.description('Проверка закрытия всплывающего окна с деталями ингредиента при клике по крестику окна')
    def test_close_window_with_details_of_ingredients_after_click_on_close_button(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.wait_load_of_main_page()
        main_page.wait_header_of_main_page()
        main_page.click_on_ingredient()
        main_page.wait_modal_window_with_ingredient_of_main_page()
        main_page.click_on_close_button_in_modal_window()
        assert main_page.wait_close_of_modal_window()

    @allure.title('Проверка увеличения счетчика ингредиента при добавлении его в корзину')
    @allure.description('Проверка увеличения счетчика в карточке ингредиента при добавлении его в корзину')
    def test_rise_counter_of_ingredient_after_move_him_on_basket(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.wait_load_of_main_page()
        main_page.wait_header_of_main_page()
        main_page.move_sauce_on_basket()
        assert main_page.get_number_of_counter_ingredient() == 1
