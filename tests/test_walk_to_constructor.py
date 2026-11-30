from locators import LoginPage, ConstructorPage
from urls import URL_LOGIN
from generators import UserGenerator
from selenium.webdriver.support import expected_conditions as EC


class SwitchTabsConstructor:

    def test_switch_tab_bulki(driver, wait, user):
        driver.get(URL_LOGIN)

        # Авторизация — без клика по «Войти» вход не выполняется
        email_input = wait.until(EC.visibility_of_element_located(LoginPage.EMAIL_INPUT))
        login = UserGenerator.generate_login()
        password = UserGenerator.generate_password()
        driver.find_element(*LoginPage.EMAIL_INPUT).send_keys(login)
        driver.find_element(*LoginPage.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginPage.LOGIN_BUTTON).click()

        # Дождаться входа: заголовок «Соберите бургер» на главной
        wait.until(EC.visibility_of_element_located(ConstructorPage.BURGER_BUILDER_TITLE))

        # Нажатие кнопки "Булки"
        bulka = wait.until(EC.element_to_be_clickable(ConstructorPage.TAB_BULKI))
        bulka.click()
        assert "tab_tab_type_current" in driver.find_element(*ConstructorPage.TAB_BULKI).get_attribute("class")

    def test_switch_tab_souce(driver, wait, user):
        driver.get(URL_LOGIN)

        # Авторизация — без клика по «Войти» вход не выполняется
        wait.until(EC.visibility_of_element_located(LoginPage.EMAIL_INPUT))
        login = UserGenerator.generate_login()
        password = UserGenerator.generate_password()
        driver.find_element(*LoginPage.EMAIL_INPUT).send_keys(login)
        driver.find_element(*LoginPage.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginPage.LOGIN_BUTTON).click()

        # Дождаться входа: заголовок «Соберите бургер» на главной
        wait.until(EC.visibility_of_element_located(ConstructorPage.BURGER_BUILDER_TITLE))
        # Нажатие кнопки "Соусы"
        souce = wait.until(EC.element_to_be_clickable(ConstructorPage.TAB_SOUCE))
        souce.click()
        assert "tab_tab_type_current" in driver.find_element(*ConstructorPage.TAB_SOUCE).get_attribute("class")

    def test_switch_tab_nachinki(driver, wait, user):
        driver.get(URL_LOGIN)

        # Авторизация — без клика по «Войти» вход не выполняется
        wait.until(EC.visibility_of_element_located(LoginPage.EMAIL_INPUT))
        login = UserGenerator.generate_login()
        password = UserGenerator.generate_password()
        driver.find_element(*LoginPage.EMAIL_INPUT).send_keys(login)
        driver.find_element(*LoginPage.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginPage.LOGIN_BUTTON).click()

        # Дождаться входа: заголовок «Соберите бургер» на главной
        wait.until(EC.visibility_of_element_located(ConstructorPage.BURGER_BUILDER_TITLE))
        # Нажатие кнопки "Начинки"
        nachinka = wait.until(EC.element_to_be_clickable(ConstructorPage.TAB_NACINKI))
        nachinka.click()
        assert "tab_tab_type_current" in driver.find_element(*ConstructorPage.TAB_NACINKI).get_attribute("class")