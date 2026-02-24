from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://webdriveruniversity.com/")

wait = WebDriverWait(driver, 15)

#  Método reutilizable
def esperar(locator, condicion):
    return wait.until(condicion(locator))

# 1. Ir a Ajax Loader
esperar((By.ID, "ajax-loader"), EC.element_to_be_clickable).click()

driver.switch_to.window(driver.window_handles[1])

# 2. Medir tiempo de carga
inicio = time.time()
esperar((By.ID, "loader"), EC.invisibility_of_element_located)
fin = time.time()

print(f"Tiempo de carga: {fin - inicio:.2f} segundos")

# 3. Click en el botón
esperar((By.ID, "button1"), EC.element_to_be_clickable).click()

# 4. Validar modal
modal = esperar((By.CLASS_NAME, "modal-content"), EC.visibility_of_element_located)

if modal.is_displayed():
    print("Modal mostrado correctamente")

input("Presiona Enter para cerrar...")
driver.quit()