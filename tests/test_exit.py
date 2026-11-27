from tests.locators import LoginPage, HeaderPage, ProfilePage
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def test_logout(driver, wait, user):

    driver.get("https://stellarburgers.education-services.ru/login")
# Авторизация
    driver.find_element(*LoginPage.EMAIL_INPUT).send_keys(user["login"])
    driver.find_element(*LoginPage.PASSWORD_INPUT).send_keys(user["password"])
    driver.find_element(*LoginPage.LOGIN_BUTTON).click()

#Переход в личный кабинет 
    driver.find_element(HeaderPage.PERSONAL_ACCOUNT).click() 

# Найди кнопку "Выход" и кликни по ней
    wait.until(EC.visibility_of_element_located((ProfilePage.LOGOUT_BUTTON)))
    driver.find_element(ProfilePage.LOGOUT_BUTTON).click()

#проверка успешного выхода (отображение главной страницы)

    name_field = wait.until(EC.visibility_of_element_located((ProfilePage.EMAIL_INPUT))) 
    assert name_field.get_attribute("value") == ""
