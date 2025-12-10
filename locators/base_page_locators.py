from selenium.webdriver.common.by import By


class BasePageLocators:
     #Локаторы для шапки страницы
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[contains(text(),'Конструктор')]") #кнопка "Конструктор"
    LIST_OF_ORDER_BUTTON = (By.XPATH, "//p[contains(text(),'Лента Заказов')]") #кнопка "Лента Заказов"
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[contains(text(),'Личный кабинет')]") #кнопка "Личный кабинет"
    LOGO = (By.XPATH, "//div[@class='AppHeader_header__logo__2D0X2']") #кнопка с логотипом
