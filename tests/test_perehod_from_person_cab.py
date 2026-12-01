from locators import LoginPage, HeaderPage, ConstructorPage, RegisterForm
from urls import URL_LOGIN, URL_REGISTER 
from generators import UserGenerator
from selenium.webdriver.support import expected_conditions as EC

class TestNavigation:
    def test_go_to_constructor_from_cabinet(self, driver, wait):
        driver.get(URL_REGISTER)
        login = UserGenerator.generate_login()   # если generate_login возвращает полный email
        password = UserGenerator.generate_password()
        
        name_input = driver.find_element(*RegisterForm.NAME)
        name_input.clear()
        name_input.send_keys("Миша")
        
        email_input = driver.find_element(*RegisterForm.EMAIL_INPUT)
        email_input.clear()
        email_input.send_keys(login)
        
        password_input = driver.find_element(*RegisterForm.PASSWORD_INPUT)
        password_input.clear()
        password_input.send_keys(password)
        
        driver.find_element(*RegisterForm.REGISTER_BUTTON).click()
        wait.until(EC.url_contains("/login"))
                
        driver.get(URL_LOGIN)

        # Сначала авторизация — без неё тест не проверяет личный кабинет
        wait.until(EC.visibility_of_element_located(LoginPage.EMAIL_INPUT))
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

        # Успешный переход: заголовок «Соберите бургер» отображается на главной
        assert wait.until(EC.visibility_of_element_located(ConstructorPage.BURGER_BUILDER_TITLE)).is_displayed(), "После клика по логотипу заголовок «Соберите бургер» не отображается"

    def test_go_to_main_from_cabinet_by_logo(self, driver, wait):
        driver.get(URL_REGISTER)
        login = UserGenerator.generate_login()   # если generate_login возвращает полный email
        password = UserGenerator.generate_password()
        
        name_input = driver.find_element(*RegisterForm.NAME)
        name_input.clear()
        name_input.send_keys("Миша")
        
        email_input = driver.find_element(*RegisterForm.EMAIL_INPUT)
        email_input.clear()
        email_input.send_keys(login)
        
        password_input = driver.find_element(*RegisterForm.PASSWORD_INPUT)
        password_input.clear()
        password_input.send_keys(password)
        
        driver.find_element(*RegisterForm.REGISTER_BUTTON).click()
        wait.until(EC.url_contains("/login"))       
        
        driver.get(URL_LOGIN)

        # Авторизация — без клика по «Войти» дальше личный кабинет не откроется
        wait.until(EC.visibility_of_element_located(LoginPage.EMAIL_INPUT))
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
        wait.until(EC.url_contains("/"))
        # Успешный переход: заголовок «Соберите бургер» отображается на главной
        
        assert wait.until(EC.visibility_of_element_located(ConstructorPage.BURGER_BUILDER_TITLE)).is_displayed(), "После клика по логотипу заголовок «Соберите бургер» не отображается"
