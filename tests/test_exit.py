from locators import LoginPage, HeaderPage, ProfilePage
from urls import URL_LOGIN
from generators import UserGenerator
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def test_logout(driver, wait):

    driver.get(URL_LOGIN)
   
# Авторизация
    login = UserGenerator.generate_login()
    password = UserGenerator.generate_password()
    driver.find_element(*LoginPage.EMAIL_INPUT).send_keys(login)
    driver.find_element(*LoginPage.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*LoginPage.LOGIN_BUTTON).click()

#Переход в личный кабинет 
    driver.find_element(HeaderPage.PERSONAL_ACCOUNT).click() 

# Найди кнопку "Выход" и кликни по ней
    wait.until(EC.visibility_of_element_located((ProfilePage.LOGOUT_BUTTON)))
    driver.find_element(ProfilePage.LOGOUT_BUTTON).click()

#проверка успешного выхода (отображение главной страницы)

    name_field = wait.until(EC.visibility_of_element_located((ProfilePage.EMAIL_INPUT))) 
    assert name_field.get_attribute("value") == ""
