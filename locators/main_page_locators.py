from selenium.webdriver.common.by import By


class MainPageLocators:
    # Локаторы на главной странице
    HEADER_TITLE = (By.XPATH, "//h1[contains(text(),'Соберите бургер')]")  #заголовок "Соберите бургер" главной страницы
    PLACE_AN_ORDER = (By.XPATH, "//button[contains(text(),'Оформить заказ')]")  #кнопка "Оформить заказ" для авторизованного пользователя
    FLUORESCENT_BUN = (By.XPATH, "//p[contains(text(),'Флюоресцентная булка R2-D3')]") #карточка Флюоресцентная булка R2-D3
    SPICY_SAUCE = (By.XPATH, "//a[@class='BurgerIngredient_ingredient__1TVf6 ml-4 mr-4 mb-8']/p[contains(text(),'Соус Spicy-X')]") #карточка Соус Spicy-X
    INGREDIENT_COUNTER = (By.XPATH, "//a[@href='/ingredient/61c0c5a71d1f82001bdaaa72']/div[@class='counter_counter__ZNLkj counter_default__28sqi']/p[@class='counter_counter__num__3nue1']") #счетчик добавленных соусов "Соус Spicy-X" в заказ
    MODAL_WINDOW = (By.XPATH, "//div[contains(@class,'Modal_modal__contentBox__sCy8X pt-10 pb-15')]") #модальное окно при клике на ингредиент
    CLOSE_BUTTON_OF_MODAL_WINDOW = (By.XPATH, "//div[contains(@class,'Modal_modal__contentBox__sCy8X pt-10 pb-15')]/following-sibling::button[@class='Modal_modal__close_modified__3V5XS Modal_modal__close__TnseK']")  #кнопка закрытия модального окна
    MODAL_WINDOW_OF_ORDER = (By.XPATH, "//div[contains(@class,'Modal_modal__contentBox__sCy8X pt-30 pb-30')]") #модальное окно с номером оформленного заказа
    START_NUMBER_OF_ORDER = (By.XPATH, "//div[@class='Modal_modal__contentBox__sCy8X pt-30 pb-30']/h2[contains(text(),'9999')]") #стартовый номер-заглшука созданного заказа во время прогрузки модального окна
    NUMBER_OF_ORDER = (By.XPATH, ".//h2[@class='Modal_modal__title_shadow__3ikwq Modal_modal__title__2L34m text text_type_digits-large mb-8']") #номер созданного заказа в модальном окне
    CLOSE_BUTTON_OF_MODAL_WINDOW_OF_ORDER = (By.XPATH, "//div[contains(@class,'Modal_modal__contentBox__sCy8X pt-30 pb-30')]/following-sibling::button[@class='Modal_modal__close_modified__3V5XS Modal_modal__close__TnseK']")  #кнопка закрытия модального окна с номером заказа
    BASKET_PLACE = (By.XPATH, "//div[@class='constructor-element constructor-element_pos_top']") #место в корзине для перетаскивания в нее ингредиентов

    # Оверлей
    OVERLAY = (By.XPATH, ".//div[contains(@class, 'Modal_modal_overlay__x2ZCr')]/parent::div") #оверлей страницы
