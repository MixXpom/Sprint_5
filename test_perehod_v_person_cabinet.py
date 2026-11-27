from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support import expected_conditions as EC


driver = webdriver.Chrome()

driver.get("https://stellarburgers.education-services.ru")
driver.find_element(By.XPATH, "html/body/div/div/header/nav/a/p[text()='Личный Кабинет']").click()
WebDriverWait(driver, 5)


email = driver.find_element(By.XPATH, "//label[text()='Email']/parent::div//input").send_keys('misha_khromyak_58111@gmail.com') 
password = driver.find_element(By.NAME, 'Пароль').send_keys('123456')

# Найди кнопку "Войти" и кликни по ней
driver.find_element(By.XPATH, "html/body/div/div/main/div/form/button").click()

driver.find_element(By.XPATH, "html/body/div/div/header/nav/a/p[text()='Личный Кабинет']").click()


wait = WebDriverWait(driver, 10)
text_profile = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'a[href="/account/profile"]'))) #проверка успешного входа (отображение главной страницы)

assert text_profile.text  == 'Профиль'


# Закрой браузер
driver.quit()