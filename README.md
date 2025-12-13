Задание 3: Автотесты для UI

Автотесты для проверки программы, которая помогает заказать бургер в Stellar Burgers

Реализованные сценарии

Описаны элементы, которые были использованы в тестах, с помощью паттерна Page Object.

Протестирована функциональность в Google Chrome и Mozilla Firefox. Подключен Allure-отчёт.



Структура проекта

Подготовлено 16 UI-тестов (8 для Google Chrome и 8 для Mozilla Firefox), распределенных по сценариям на 2 файла в папке tests:

Тесты (10 тестов, файл test_main_functionality.py) проверки основной функциональности:
- переход по клику на «Конструктор» (тест test_click_on_constructor_button).
- переход по клику на раздел «Лента заказов» (тест test_click_on_list_of_order_button).
- если кликнуть на ингредиент, появится всплывающее окно с деталями (тест test_open_window_with_details_of_ingredients_after_click_on_ingredient).
- всплывающее окно закрывается кликом по крестику (тест test_close_window_with_details_of_ingredients_after_click_on_close_button).
- при добавлении ингредиента в заказ счётчик этого ингредиента увеличивается (тест test_rise_counter_of_ingredient_after_move_him_on_basket).

Тесты (6 тестов, файл test_list_of_order.py) проверки функциональности раздела "Лента заказов":
- при создании нового заказа счётчик «Выполнено за всё время» увеличивается (тест test_rise_counter_order_of_all_time_after_order).
- при создании нового заказа счётчик «Выполнено за сегодня» увеличивается (тест test_rise_counter_order_of_today_time_after_order).
- после оформления заказа его номер появляется в разделе «В работе» (тест test_apears_number_of_order_in_work_section_after_order).


Файл c фикстурами conftest.py:
- driver - фикстура инициализации WebDriver для двух браузеров (Google Chrome и Mozilla Firefox)
- driver_main_page - фикстура инициализации WebDriver для двух браузеров (Google Chrome и Mozilla Firefox) и открытия главной страницы сервиса
- register_and_cleanup_user - фикстура создания и удаления пользователя через api ручки
- login_user - фикстура авторизации созданного пользователя

Файл helper.py - генерация регистрационных данных для пользователя

Файл curl.py - адреса страниц сервиса и api ручек

Папка с локаторами для страниц сервиса locators:
- файл auth_page_locators.py - локаторы, применимые для страницы авторизации пользователя

- файл base_page_locators.py - локаторы, применимые для любой страницы сервиса

- файл list_of_order_page_locators.py - локаторы, применимые для страницы со статусом сформированного заказа

- файл main_page_locators.py - локаторы, применимые для главной страницы сервиса

Папка с методами для страниц сервиса pages:

- файл auth_page.py - методы, применимые для страницы авторизации пользователя

- файл base_page.py - методы, применимые для любой для страницы сервиса

- файл list_of_order_page.py - методы, применимые для страницы со статусом сформированного заказа

- файл main_page.py - методы, применимые для главной страницы сервиса

Папка Allure с результатами тестов allure-results.

Зависимости, используемые в тестах - файл requirements.txt

Установка зависимостей

$ pip3 install -r requirements.txt

Запуск всех тестов и запись отчетов:
$ pytest --alluredir=allure_results

Просмотр отчетов по прогону тестов в html:
$ allure serve allure_results
