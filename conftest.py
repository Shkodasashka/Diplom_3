import pytest
import requests
from selenium import webdriver
from curl import Url
from pages.main_page import MainPage
from pages.auth_page import AuthPage
from locators.auth_page_locators import AuthPageLocators
from helper import Createnewuser


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        driver = webdriver.Chrome()
        driver.maximize_window()
    elif request.param == "firefox":
        driver = webdriver.Firefox()
        driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture(params=["chrome", "firefox"])
def driver_main_page(request):
    if request.param == "chrome":
        driver = webdriver.Chrome()
        driver.maximize_window()
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.wait_load_of_main_page()
        main_page.wait_header_of_main_page()
    elif request.param == "firefox":
        driver = webdriver.Firefox()
        driver.maximize_window()
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.wait_load_of_main_page()
        main_page.wait_header_of_main_page()        
    yield main_page
    driver.quit()


@pytest.fixture(scope="function")
def register_and_cleanup_user():
    user_data = Createnewuser.create_new_user()
    create_unique_user_request = requests.post(Url.create_user, json=user_data)
    accessToken = create_unique_user_request.json()['accessToken']
    assert create_unique_user_request.status_code == 200
    assert accessToken is not None
    yield user_data
    delete_request = requests.delete(Url.delete_user,  headers = {"authorization": accessToken})
    assert delete_request.status_code == 202


@pytest.fixture(scope="function")
def login_user(driver, register_and_cleanup_user):
    auth_page = AuthPage(driver)
    auth_page.open_auth_page()
    auth_page.wait_load_of_auth_page()
    auth_page.wait_header_of_auth_page()
    auth_page.click_on_field_email()
    auth_page.input_email(register_and_cleanup_user)
    auth_page.click_on_field_password()
    auth_page.input_password(register_and_cleanup_user)
    auth_page.click_on_button_sign()
    return driver
