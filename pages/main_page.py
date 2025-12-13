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

    @allure.step('Клик по крестику в модальном окне с информацией об ингредиенте')
    def click_on_close_button_in_modal_window(self):
        self.click_on_element(MainPageLocators.CLOSE_BUTTON_OF_MODAL_WINDOW)

    @allure.step("Ожидание закрытия модального окна с ингредиентом")
    def wait_close_of_modal_window(self):
        return self.wait_for_element_hide(MainPageLocators.MODAL_WINDOW)

    @allure.step("Перетащить Соус Spicy-X в корзину")
    def move_sauce_on_basket(self):
        source = self.wait_and_find_element(MainPageLocators.SPICY_SAUCE)
        target = self.wait_and_find_element(MainPageLocators.BASKET_PLACE)
        self.drag_and_drop_element(source, target)

    @allure.step("Получение цифры счетчика ингредиента")
    def get_number_of_counter_ingredient(self):
        number = self.get_text_of_element(MainPageLocators.INGREDIENT_COUNTER)
        return int(number)

    @allure.step("Перетащить флюоресцентную булку R2-D3 в корзину")
    def move_bun_on_basket(self):
        source = self.wait_and_find_element(MainPageLocators.FLUORESCENT_BUN)
        target = self.wait_and_find_element(MainPageLocators.BASKET_PLACE)
        self.drag_and_drop_element(source, target)

    @allure.step('Клик по кнопке "Оформить заказ"')
    def click_on_order_button(self):
        self.click_on_element(MainPageLocators.PLACE_AN_ORDER)

    @allure.step('Ожидание появления модального окна с номером созданного заказа')
    def wait_modal_window_with_number_of_order(self):
        return self.wait_element(MainPageLocators.MODAL_WINDOW_OF_ORDER)

    @allure.step('Клик по крестику в модальном окне с номером созданного заказа')
    def click_on_close_button_in_modal_window_number_of_order(self):
        self.click_on_element(MainPageLocators.CLOSE_BUTTON_OF_MODAL_WINDOW_OF_ORDER)

    @allure.step("Ожидание закрытия модального окна с номером заказа")
    def wait_close_of_modal_window_with_number_of_order(self):
        self.wait_for_element_hide(MainPageLocators.MODAL_WINDOW_OF_ORDER)

    @allure.step('Ожидание смены номера 9999 на номер созданного заказа')
    def wait_number_of_order_in_modal_window(self):
        self.wait_for_element_hide(MainPageLocators.START_NUMBER_OF_ORDER)
        return self.wait_element(MainPageLocators.NUMBER_OF_ORDER)

    @allure.step("Закрыть модальное окно успешного заказа")
    def close_order_success_modal(self):
        self.wait_load_of_main_page()
        self.wait_modal_window_with_number_of_order()
        self.wait_number_of_order_in_modal_window()
        self.click_on_close_button_in_modal_window_number_of_order()
        self.wait_close_of_modal_window_with_number_of_order()

    @allure.step('Получение номера заказа в модальном окне')
    def get_number_of_order_in_modal_window(self):
        self.wait_load_of_main_page()
        self.wait_modal_window_with_number_of_order()
        self.wait_number_of_order_in_modal_window()
        number = self.get_text_of_element(MainPageLocators.NUMBER_OF_ORDER)
        return int(number)
