from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions


driver = webdriver.Chrome()

driver.get("https://stellarburgers.education-services.ru")
driver.find_element(By.XPATH, "html/body/div/div/main/section/div/button[text()='Войти в аккаунт']").click()
WebDriverWait(driver, 5)


email = driver.find_element(By.XPATH, "//label[text()='Email']/parent::div//input").send_keys('misha_khromyak_58111@gmail.com') 
password = driver.find_element(By.NAME, 'Пароль').send_keys('123456')

# Найди кнопку "Войти" и кликни по ней
driver.find_element(By.XPATH, "html/body/div/div/main/div/form/button").click()

cabinet = driver.find_element(By.XPATH, "//p[text()='Конструктор']").text #проверка успешного входа (отображение главной страницы)

assert cabinet == 'Конструктор'


# Закрой браузер
driver.quit()