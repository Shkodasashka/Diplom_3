import allure
from curl import Url
from pages.base_page import BasePage
from locators.base_page_locators import BasePageLocators
from locators.auth_page_locators import AuthPageLocators


class AuthPage(BasePage):
    @allure.step('Открытие страницы авторизации')
    def open_auth_page(self):
        self.open_page(Url.auth_page)

    @allure.step("Дождаться загрузки страницы авторизации")
    def wait_load_of_auth_page(self):
        self.wait_for_element_hide(AuthPageLocators.OVERLAY)

    @allure.step('Ожидание появления заголовка страницы авторизации')
    def wait_header_of_auth_page(self):
        return self.wait_element(AuthPageLocators.HEADER_TITLE)

    @allure.step('Клик на кнопку конструктора в шапке')
    def click_on_constructor_button_in_header(self):
        self.click_on_element(BasePageLocators.CONSTRUCTOR_BUTTON)
