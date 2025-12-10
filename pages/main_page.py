import allure
from curl import Url
from pages.base_page import BasePage
from locators.base_page_locators import BasePageLocators
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
    @allure.step('Открытие главной страницы сервиса')
    def open_main_page(self):
        self.open_page(Url.main_page)

    @allure.step("Дождаться загрузки главной страницы")
    def wait_load_of_main_page(self):
        self.wait_for_element_hide(MainPageLocators.OVERLAY)

    @allure.step('Ожидание появления заголовка главной страницы')
    def wait_header_of_main_page(self):
        return self.wait_element(MainPageLocators.HEADER_TITLE)

    @allure.step('Клик на кнопку "Лента заказов" в шапке')
    def click_on_list_of_order_in_header(self):
        self.click_on_element(BasePageLocators.LIST_OF_ORDER_BUTTON)

    @allure.step('Клик на ингредиент Соус Spicy-X')
    def click_on_ingredient(self):
        self.click_on_element(MainPageLocators.SPICY_SAUCE)

    @allure.step('Ожидание появления модального окна с информацией об ингредиенте')
    def wait_modal_window_with_ingredient_of_main_page(self):
        return self.wait_element(MainPageLocators.MODAL_WINDOW)
