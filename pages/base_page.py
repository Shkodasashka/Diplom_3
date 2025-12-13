import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from seletools.actions import drag_and_drop


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step('Открытие страницы в браузере')
    def open_page(self, url):
        self.driver.get(url)

    @allure.step('Ожидание кликабельности элемента и клик на элемент')
    def click_on_element(self, locator):
        element = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(locator))
        element.click()

    @allure.step('Ожидание загрузки элемента')
    def wait_element(self, locator):
        return WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))

    @allure.step('Ожидание загрузки и поиск элемента')
    def wait_and_find_element(self, locator):
        self.wait_element(locator)
        return self.driver.find_element(*locator)

    @allure.step('Получить текст элемента')
    def get_text_of_element(self, locator):
        return self.wait_element(locator).text


    @allure.step('Ввести значение в поле ввода')
    def input_keys_in_field(self, locator, keys):
        return self.driver.find_element(*locator).send_keys(keys)

    @allure.step("Подождать пока элемент станет невидимым")
    def wait_for_element_hide(self, locator):
        return WebDriverWait(self.driver, timeout=10).until(EC.invisibility_of_element_located(locator))

    @allure.step("Перетащить элемент")
    def drag_and_drop_element(self, source, target):
        drag_and_drop(self.driver, source, target)
