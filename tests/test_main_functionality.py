import allure
import pytest
from pages.auth_page import AuthPage
from pages.main_page import MainPage
from locators.main_page_locators import MainPageLocators


class TestMainFunctionality:
    @allure.title('Проверка перехода по клику на кнопку "Конструктор" в шапке сервиса')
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
        main_page.wait_header_of_main_page()
        assert main_page.get_text_of_header(MainPageLocators.HEADER_TITLE) == "Соберите бургер"
