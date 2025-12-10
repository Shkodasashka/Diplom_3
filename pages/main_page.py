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
    
    @allure.step('Получить текст заголовка страницы')
    def get_text_of_header(self, locator):
        return self.get_text_of_element(locator)