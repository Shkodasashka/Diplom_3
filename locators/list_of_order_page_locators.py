from selenium.webdriver.common.by import By


class ListOfOrderPageLocators:
     #Локаторы для страницы с лентой заказов
     HEADER_TITLE = (By.XPATH, "//h1[contains(text(),'Лента заказов')]")  #заголовок "Лента заказов" главной страницы
     TOTAL_ORDER_COUNTER = (By.XPATH, "//p[contains(text(),'Выполнено за все время:')]/following-sibling::p[@class='OrderFeed_number__2MbrQ text text_type_digits-large']") # счетчк числа заказов, выполненных за все время
     TODAY_ORDER_COUNTER = (By.XPATH, "//p[contains(text(),'Выполнено за сегодня:')]/following-sibling::p[@class='OrderFeed_number__2MbrQ text text_type_digits-large']") # счетчк числа заказов, выполненных за сегодня 
     NUMBER_OF_ORDER = (By.XPATH, "//ul[@class='OrderFeed_orderListReady__1YFem OrderFeed_orderList__cBvyi']/li") #номер заказа в разделе «В работе»
     TEXT_ALL_CURRENT_ORDERS_ARE_READY = (By.XPATH, "//li[contains(text(),'Все текущие заказы готовы!')]") #текст "Все текущие заказы готовы!" в разделе «В работе»
     OVERLAY = (By.XPATH, ".//div[contains(@class, 'Modal_modal_overlay__x2ZCr')]/parent::div")  # оверлей
