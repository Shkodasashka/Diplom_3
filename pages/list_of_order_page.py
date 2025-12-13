import allure
from pages.base_page import BasePage
from locators.base_page_locators import BasePageLocators
from locators.list_of_order_page_locators import ListOfOrderPageLocators


class ListOfOrderPage(BasePage):
    @allure.step("Дождаться загрузки страницы с лентой заказов")
    def wait_load_of_list_of_order_page(self):
        self.wait_for_element_hide(ListOfOrderPageLocators.OVERLAY)

    @allure.step('Ожидание появления заголовка страницы с лентой заказов')
    def wait_header_of_list_of_order_page(self):
        return self.wait_element(ListOfOrderPageLocators.HEADER_TITLE)

    @allure.step('Ожидание появления цифры счетчика "Выполнено за все время:"')
    def wait_number_of_counter_all_time_order(self):
        return self.wait_element(ListOfOrderPageLocators.TOTAL_ORDER_COUNTER)

    @allure.step('Ожидание появления цифры счетчика "Выполнено за сегодня:"')
    def wait_number_of_counter_today_time_order(self):
        return self.wait_element(ListOfOrderPageLocators.TODAY_ORDER_COUNTER)

    @allure.step('Ожидание смены текста "Все текущие заказы готовы!" на номера заказа в разделе "В работе"')
    def wait_number_of_order_in_work(self):
        self.wait_for_element_hide(ListOfOrderPageLocators.TEXT_ALL_CURRENT_ORDERS_ARE_READY)
        return self.wait_element(ListOfOrderPageLocators.NUMBER_OF_ORDER)

    @allure.step('Получение цифры счетчика "Выполнено за все время:"')
    def get_number_of_counter_all_time_order(self):
        self.wait_number_of_counter_all_time_order()
        number = self.get_text_of_element(ListOfOrderPageLocators.TOTAL_ORDER_COUNTER)
        return int(number)

    @allure.step('Получение цифры счетчика "Выполнено за сегодня:"')
    def get_number_of_counter_today_time_order(self):
        self.wait_number_of_counter_today_time_order()
        number = self.get_text_of_element(ListOfOrderPageLocators.TODAY_ORDER_COUNTER)
        return int(number)

    @allure.step('Клик на кнопку конструктора в шапке')
    def click_on_constructor_button_in_header(self):
        self.click_on_element(BasePageLocators.CONSTRUCTOR_BUTTON)

    @allure.step('Получение номера заказа в разделе "В работе"')
    def get_number_of_order_in_work(self):
        self.wait_number_of_order_in_work()
        number = self.get_text_of_element(ListOfOrderPageLocators.NUMBER_OF_ORDER)
        return int(number)
