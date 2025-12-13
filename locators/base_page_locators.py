from selenium.webdriver.common.by import By


class BasePageLocators:
     #Локаторы для шапки страницы
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[contains(text(),'Конструктор')]") #кнопка "Конструктор"
    LIST_OF_ORDER_BUTTON = (By.XPATH, "//p[contains(text(),'Лента Заказов')]") #кнопка "Лента Заказов"

