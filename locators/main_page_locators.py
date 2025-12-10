from selenium.webdriver.common.by import By


class MainPageLocators:
    # Локаторы на главной странице
    HEADER_TITLE = (By.XPATH, "//h1[contains(text(),'Соберите бургер')]")  #заголовок "Соберите бургер" главной страницы
    PLACE_AN_ORDER = (By.XPATH, "//button[contains(text(),'Оформить заказ')]")  #кнопка "Оформить заказ" для авторизованного пользователя
    SIGN_IN_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(),'Войти в аккаунт')]")  #кнопка "Войти в аккаунт" для неавторизованного пользователя
    FLUORESCENT_BUN = (By.XPATH, "//p[contains(text(),'Флюоресцентная булка R2-D3')]") #карточка Флюоресцентная булка R2-D3
    SPICY_SAUCE = (By.XPATH, "//a[@class='BurgerIngredient_ingredient__1TVf6 ml-4 mr-4 mb-8']/p[contains(text(),'Соус Spicy-X')]") #карточка Соус Spicy-X
    INGREDIENT_COUNTER = (By.XPATH, "//a[@href='/ingredient/61c0c5a71d1f82001bdaaa72']/div[@class='counter_counter__ZNLkj counter_default__28sqi']/p[@class='counter_counter__num__3nue1']") #счетчик добавленных соусов "Соус Spicy-X" в заказ
    MODAL_WINDOW = (By.XPATH, "//div[contains(@class,'Modal_modal__contentBox__sCy8X pt-10 pb-15')]") #модальное окно при клике на ингредиент
    CLOSE_BUTTON_OF_MODAL_WINDOW = (By.XPATH, "//div[contains(@class,'Modal_modal__contentBox__sCy8X pt-10 pb-15')]/following-sibling::button[@class='Modal_modal__close_modified__3V5XS Modal_modal__close__TnseK']")  #кнопка закрытия модального окна
    OVERLAY = (By.XPATH, "//section[@class='Modal_modal__P3_V5']/div[@class='Modal_modal_overlay__x2ZCr']") #оверлей страницы
    OVERLAY_MODAL = (By.XPATH, "//section[@class='Modal_modal_opened__3ISw4 Modal_modal__P3_V5']/div[@class='Modal_modal_overlay__x2ZCr']") #оверлей за модальным окном
    OVERLAY_IMAGE = (By.XPATH, "//img[@alt='loading animation']") #оверлей загрузки изображения
    BASKET_PLACE = (By.XPATH, "//div[@class='constructor-element constructor-element_pos_top']") #место в корзине для перетаскивания в нее ингредиентов
