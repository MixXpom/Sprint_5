import pytest
from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import *
from generators import generate_login, generate_password

@pytest.fixture(scope="function")
def driver():
    options = webdriver.ChromeOptions()
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()

@pytest.fixture(scope="function")
def user():
    """Случайные логин и пароль для каждого теста."""
    return {
        "login": generate_login(),
        "password": generate_password(),
    }

@pytest.fixture(scope="function")
def wait(driver):
    """Явное ожидание: 10 секунд по умолчанию для всех тестов."""
    return WebDriverWait(driver, 10)