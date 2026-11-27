from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://stellarburgers.education-services.ru/register")

name = driver.find_element(By.XPATH, "//div[label[text()='Имя']]/input").send_keys('Миша') # ввод имени в поле Имя
email = driver.find_element(By.XPATH, "//label[text()='Email']/parent::div//input").send_keys('misha_khromyak_58111@gmail.com')  # Поле почты

password = driver.find_element(By.NAME, 'Пароль').send_keys('123456')  #поле пороля


# Найди кнопку "Войти" и кликни по ней
driver.find_element(By.XPATH, "html/body/div/div/main/div/form/button").click()

# Закрой браузер
driver.quit()