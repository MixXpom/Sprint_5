from urls import BASE_URL
from generators import UserGenerator
from locators import HeaderPage, LoginPage, ProfilePage
from selenium.webdriver.support import expected_conditions as EC


def test_profile_section_visible_after_login(driver, wait, user):
    driver.get(BASE_URL)

    # Переход в личный кабинет с главной — открывается форма логина
    account_link = wait.until(EC.element_to_be_clickable(HeaderPage.PERSONAL_ACCOUNT))
    account_link.click()

    # Авторизация
    wait.until(EC.visibility_of_element_located(LoginPage.EMAIL_INPUT))
    login = UserGenerator.generate_login()
    password = UserGenerator.generate_password()
    driver.find_element(*LoginPage.EMAIL_INPUT).send_keys(login)
    driver.find_element(*LoginPage.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*LoginPage.LOGIN_BUTTON).click()

    # Дождаться входа
    wait.until(EC.visibility_of_element_located(HeaderPage.PERSONAL_ACCOUNT))

    # Повторный переход в личный кабинет
    account_link = wait.until(EC.element_to_be_clickable(HeaderPage.PERSONAL_ACCOUNT))
    account_link.click()

    # На странице кабинета видна ссылка «Профиль»
    profile_link = wait.until(EC.visibility_of_element_located(ProfilePage.PROFILE_LINK))
    assert profile_link.text == "Профиль"
    