from locators import LoginPage, HeaderPage, ConstructorPage
from selenium.webdriver.support import expected_conditions as EC


def test_go_to_constructor_from_cabinet(driver, wait, user):
    driver.get("https://stellarburgers.education-services.ru/login")

    # Сначала авторизация — без неё тест не проверяет личный кабинет
    email_input = wait.until(EC.visibility_of_element_located(LoginPage.EMAIL_INPUT))
    driver.find_element(*LoginPage.EMAIL_INPUT).send_keys(user["login"])
    driver.find_element(*LoginPage.PASSWORD_INPUT).send_keys(user["password"])
    driver.find_element(*LoginPage.LOGIN_BUTTON).click()

    # Дождаться входа: «Личный Кабинет» виден только авторизованному
    wait.until(EC.visibility_of_element_located(HeaderPage.PERSONAL_ACCOUNT))

    # Переход в личный кабинет
    account_link = wait.until(EC.element_to_be_clickable(HeaderPage.PERSONAL_ACCOUNT))
    account_link.click()

    # Возврат в конструктор по ссылке «Конструктор» в шапке
    constructor_link = wait.until(EC.element_to_be_clickable(HeaderPage.CONSTRUCTOR_LINK))
    constructor_link.click()

# Успешный переход: заголовок «Соберите бургер» на главной
    title = wait.until(EC.visibility_of_element_located(ConstructorPage.BURGER_BUILDER_TITLE))
    assert title.text == "Соберите бургер"
    