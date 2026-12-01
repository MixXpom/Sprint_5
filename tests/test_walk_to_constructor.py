from locators import LoginPage, ConstructorPage, RegisterForm
from urls import URL_LOGIN, URL_REGISTER
from generators import UserGenerator
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException


class TestSwitchTabsConstructor:

    def test_switch_tab_bulki(self, driver, wait):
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
                
   
        # Авторизация — без клика по «Войти» вход не выполняется
        email_input = wait.until(EC.visibility_of_element_located(LoginPage.EMAIL_INPUT))
        driver.find_element(*LoginPage.EMAIL_INPUT).send_keys(login)
        driver.find_element(*LoginPage.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginPage.LOGIN_BUTTON).click()

        # Дождаться входа: заголовок «Соберите бургер» на главной
        wait.until(EC.visibility_of_element_located(ConstructorPage.BURGER_BUILDER_TITLE))

        # Нажатие кнопки "Булки"
        tab = wait.until(EC.element_to_be_clickable(ConstructorPage.TAB_BULKI))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", tab)
        try:
            tab.click()
        except ElementClickInterceptedException:
            driver.execute_script("arguments[0].click();", tab)

        assert wait.until(EC.text_to_be_present_in_element_attribute(ConstructorPage.TAB_BULKI, "class", "tab_tab_type_current")), "После клика вкладка «Булки» не стала активной"

    def test_switch_tab_souce(self, driver, wait):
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

        # Авторизация — без клика по «Войти» вход не выполняется
        wait.until(EC.visibility_of_element_located(LoginPage.EMAIL_INPUT))
        driver.find_element(*LoginPage.EMAIL_INPUT).send_keys(login)
        driver.find_element(*LoginPage.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginPage.LOGIN_BUTTON).click()

        # Дождаться входа: заголовок «Соберите бургер» на главной
        wait.until(EC.visibility_of_element_located(ConstructorPage.BURGER_BUILDER_TITLE))
        # Нажатие кнопки "Соусы"
        souce = wait.until(EC.element_to_be_clickable(ConstructorPage.TAB_SOUCE))
        souce.click()

        assert "tab_tab_type_current" in driver.find_element(*ConstructorPage.TAB_SOUCE).get_attribute("class")

    def test_switch_tab_nachinki(self, driver, wait):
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

        # Авторизация — без клика по «Войти» вход не выполняется
        wait.until(EC.visibility_of_element_located(LoginPage.EMAIL_INPUT))
        driver.find_element(*LoginPage.EMAIL_INPUT).send_keys(login)
        driver.find_element(*LoginPage.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginPage.LOGIN_BUTTON).click()

        # Дождаться входа: заголовок «Соберите бургер» на главной
        wait.until(EC.visibility_of_element_located(ConstructorPage.BURGER_BUILDER_TITLE))
       
        # Нажатие кнопки "Начинки"
        nachinka = wait.until(EC.element_to_be_clickable(ConstructorPage.TAB_NACINKI))
        nachinka.click()

        assert "tab_tab_type_current" in driver.find_element(*ConstructorPage.TAB_NACINKI).get_attribute("class")


       