from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Edge()
driver.maximize_window()

print("Abriendo página...")
driver.get("https://www.saucedemo.com/")

time.sleep(1) 

print("Iniciando sesión...")
driver.find_element(By.NAME, "user-name").send_keys("standard_user")
time.sleep(1)

driver.find_element(By.NAME, "password").send_keys("secret_sauce")
time.sleep(1)

driver.find_element(By.ID, "login-button").click()
time.sleep(1)

print("En la página de productos...")
time.sleep(1)

print("Agregando producto...")
driver.find_element(
    By.XPATH,
    '//div[contains(text(),"T-Shirt")]/ancestor::div[@class="inventory_item"]//button'
).click()

time.sleep(1)

print("Entrando al carrito...")
driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

time.sleep(1)

input("Presiona ENTER para cerrar...")
driver.quit()
