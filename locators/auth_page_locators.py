from selenium.webdriver.common.by import By


class AuthPageLocators:
    # Локаторы на странице с формой входа
    SIGN_BUTTON = (By.XPATH, "//button[contains(text(),'Войти')]") #кнопка "Войти"
    EMAIL_SIGN = (By.XPATH, "//label[contains(text(),'Email')]/following-sibling::input")  #поле ввода почты
    PASSWORD_SIGN = (By.XPATH, "//label[contains(text(),'Пароль')]/following-sibling::input")  #поле ввода пароля
    HEADER_TITLE = (By.XPATH, "//h2[contains(text(),'Вход')]")  #заголовок "Вход" страницы авторизации
    OVERLAY = (By.XPATH, ".//div[contains(@class, 'Modal_modal_overlay__x2ZCr')]/parent::div") #оверлей
