import pytest
from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from tests.locators import *

@pytest.fixture(scope="function")
def driver():
    options = webdriver.ChromeOptions()
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


@pytest.fixture
def fill_registration_form(browser):
    browser.find_element(*EMAIL).send_keys('misha_khromyak_58111@gmail.com')
    browser.find_element(PASSWORD).send_keys('123456')
    browser.find_element(BUTTON_LOGIN).click()

@pytest.fixture(scope="function")
def wait(driver):
    """Явное ожидание: 10 секунд по умолчанию для всех тестов."""
    return WebDriverWait(driver, 10)