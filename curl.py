class Url():
    main_page = 'https://stellarburgers.education-services.ru'  #главная страница для неавторизованного пользователя
    auth_page = f'{main_page}/login' #страница входа заргестрированного пользователя
    sign_page = f'{main_page}/' #главная страница для авторизованного пользователя
    list_of_order_page = f'{main_page}/feed' #страница с листом заказов
