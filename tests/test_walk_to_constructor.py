from locators import LoginPage, ConstructorPage
from selenium.webdriver.support import expected_conditions as EC


ACTIVE_CLASS = "tab_tab_type_current"


def test_switch_tabs_in_constructor(driver, wait, user):
    driver.get("https://stellarburgers.education-services.ru/login")

    # Авторизация — без клика по «Войти» вход не выполняется
    email_input = wait.until(EC.visibility_of_element_located(LoginPage.EMAIL_INPUT))
    driver.find_element(*LoginPage.EMAIL_INPUT).send_keys(user["login"])
    driver.find_element(*LoginPage.PASSWORD_INPUT).send_keys(user["password"])
    driver.find_element(*LoginPage.LOGIN_BUTTON).click()

    # Дождаться входа: заголовок «Соберите бургер» на главной
    wait.until(EC.visibility_of_element_located(ConstructorPage.BURGER_BUILDER_TITLE))

    # Нажатие кнопки "Булки"
    bulka = wait.until(EC.element_to_be_clickable(ConstructorPage.TAB_BULKI))
    bulka.click()
    assert ACTIVE_CLASS in driver.find_element(*ConstructorPage.TAB_BULKI).get_attribute("class")

    # Нажатие кнопки "Соусы"
    souce = wait.until(EC.element_to_be_clickable(ConstructorPage.TAB_SOUСE))
    souce.click()
    assert ACTIVE_CLASS in driver.find_element(*ConstructorPage.TAB_SOUСE).get_attribute("class")

    # Нажатие кнопки "Начинки"
    nachinka = wait.until(EC.element_to_be_clickable(ConstructorPage.TAB_NACINKI))
    nachinka.click()
    assert ACTIVE_CLASS in driver.find_element(*ConstructorPage.TAB_NACINKI).get_attribute("class")