from locators import HeaderPage, LoginPage
from selenium.webdriver.support import expected_conditions as EC


def test_login_via_personal_cabinet(driver, wait, user):
    driver.get("https://stellarburgers.education-services.ru")

    account_link = wait.until(EC.element_to_be_clickable(HeaderPage.PERSONAL_ACCOUNT))
    account_link.click()

# Авторизация
    email_input = wait.until(EC.visibility_of_element_located(LoginPage.EMAIL_INPUT))

    driver.find_element(*LoginPage.EMAIL_INPUT).send_keys(user["login"])
        driver.find_element(*LoginPage.PASSWORD_INPUT).send_keys(user["password"])
    driver.find_element(*LoginPage.LOGIN_BUTTON).click()

 # Успешный вход: пользователь снова на главной, видна ссылка «Конструктор»
    wait.until(EC.visibility_of_element_located(HeaderPage.CONSTRUCTOR_LINK))
    constructor_link = driver.find_element(HeaderPage.CONSTRUCTOR_LINK).text
    assert constructor_link  == 'Конструктор'

