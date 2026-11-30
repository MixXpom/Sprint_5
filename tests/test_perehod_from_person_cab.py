from locators import LoginPage, HeaderPage, ConstructorPage
from urls import URL_LOGIN
from generators import UserGenerator
from selenium.webdriver.support import expected_conditions as EC

class TestNavigation:
    def test_go_to_constructor_from_cabinet(driver, wait, user):
        driver.get(URL_LOGIN)

        # Сначала авторизация — без неё тест не проверяет личный кабинет
        wait.until(EC.visibility_of_element_located(LoginPage.EMAIL_INPUT))
        login = UserGenerator.generate_login()
        password = UserGenerator.generate_password()
        driver.find_element(*LoginPage.EMAIL_INPUT).send_keys(login)
        driver.find_element(*LoginPage.PASSWORD_INPUT).send_keys(password)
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

    def test_go_to_main_from_cabinet_by_logo(driver, wait, user):
        driver.get(URL_LOGIN)

        # Авторизация — без клика по «Войти» дальше личный кабинет не откроется
        wait.until(EC.visibility_of_element_located(LoginPage.EMAIL_INPUT))
        login = UserGenerator.generate_login()
        password = UserGenerator.generate_password()
        driver.find_element(*LoginPage.EMAIL_INPUT).send_keys(login)
        driver.find_element(*LoginPage.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginPage.LOGIN_BUTTON).click()
        
        # Дождаться входа: «Личный Кабинет» виден только авторизованному
        wait.until(EC.visibility_of_element_located(HeaderPage.PERSONAL_ACCOUNT))

        # Переход в личный кабинет
        account_link = wait.until(EC.element_to_be_clickable(HeaderPage.PERSONAL_ACCOUNT))
        account_link.click()

        # Возврат на главную по клику на логотип
        logo = wait.until(EC.element_to_be_clickable(HeaderPage.LOGO))
        logo.click()

    # Успешный переход: заголовок «Соберите бургер» на главной
        title = wait.until(EC.visibility_of_element_located(ConstructorPage.BURGER_BUILDER_TITLE))
        assert title.text == "Соберите бургер"
    