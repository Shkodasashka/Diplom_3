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

    @allure.step('Клик на поле для ввода почты')
    def click_on_field_email(self):
        self.click_on_element(AuthPageLocators.EMAIL_SIGN)

    @allure.step('Ввод почты зарегестрированного пользователя в поле email')
    def input_email(self, test_data_user):
        self.input_keys_in_field(AuthPageLocators.EMAIL_SIGN, test_data_user['email'])

    @allure.step('Клик на поле для ввода пароля')
    def click_on_field_password(self):
        self.click_on_element(AuthPageLocators.PASSWORD_SIGN)

    @allure.step('Ввод пароля зарегестрированного пользователя в поле password')
    def input_password(self, test_data_user):
        self.input_keys_in_field(AuthPageLocators.PASSWORD_SIGN, test_data_user['password'])

    @allure.step('Клик на кнопку "Войти"')
    def click_on_button_sign(self):
        self.click_on_element(AuthPageLocators.SIGN_BUTTON)
