class Url():
    main_site = 'https://stellarburgers.education-services.ru'  #главная страница для неавторизованного пользователя
    auth_site = f'{main_site}/login' #страница входа заргестрированного пользователя
    sign_site = f'{main_site}/' #главная страница для авторизованного пользователя
    list_of_order_site = f'{main_site}/feed' #страница с листом заказов
