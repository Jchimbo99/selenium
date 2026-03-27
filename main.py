from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import random

def escribir_lento(elemento, texto):
    for letra in texto:
        elemento.send_keys(letra)
        time.sleep(random.uniform(0.05, 0.15))

service = Service(executable_path="msedgedriver.exe")
driver = webdriver.Edge(service=service)
driver.maximize_window()
wait = WebDriverWait(driver, 15)

driver.get("http://localhost:4200/")

# REGISTRO ADMIN
registro_link = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@href='/registro']")))
registro_link.click()
wait.until(EC.presence_of_element_located((By.ID, "nombre")))

numero = random.randint(1, 1000)
usuario_admin = f"Admin{numero}"
correo_admin = f"admin{numero}@gmail.com"
password = "123456789"

escribir_lento(driver.find_element(By.ID, "nombre"), usuario_admin)
escribir_lento(driver.find_element(By.ID, "direccion"), "Quito")
driver.find_element(By.ID, "fechaNacimiento").send_keys("25-11-2000")
escribir_lento(driver.find_element(By.ID, "correo"), correo_admin)
escribir_lento(driver.find_element(By.ID, "password"), password)
rol = driver.find_element(By.ID, "rol")
rol.click()
rol.send_keys("ADMIN")

driver.find_element(By.XPATH, "//button[@type='submit']").click()

try:
    wait.until(EC.alert_is_present())
    driver.switch_to.alert.accept()
except:
    pass

# LOGIN ADMIN
login_link = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@href='/login']")))
login_link.click()
wait.until(EC.presence_of_element_located((By.ID, "usuario")))

escribir_lento(driver.find_element(By.ID, "usuario"), usuario_admin)
escribir_lento(driver.find_element(By.ID, "password"), password)
driver.find_element(By.XPATH, "//button[@type='submit']").click()

# PRODUCTOS
productos_link = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@href='/productos']")))
productos_link.click()
wait.until(EC.presence_of_element_located((By.CLASS_NAME, "producto-card")))

btn_nuevo = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Añadir Nuevo Producto')]")))
btn_nuevo.click()
wait.until(EC.presence_of_element_located((By.ID, "nombre")))

nombre_producto = f"Pan de Leche {random.randint(1, 1000)}"
nombre_producto_creado = nombre_producto

escribir_lento(driver.find_element(By.ID, "nombre"), nombre_producto)
escribir_lento(driver.find_element(By.ID, "descripcion"), "Pan suave y delicioso")
driver.find_element(By.ID, "precio").send_keys("2.50")
categoria = driver.find_element(By.ID, "categoria")
categoria.click()
categoria.send_keys("panes")
driver.find_element(By.ID, "imagenUrl").send_keys("https://www.hola.com/horizon/landscape/918cb28d3a78-pan-leche-t.jpg?im=Resize=(1200)")

driver.find_element(By.ID, "nuevo").click()
driver.find_element(By.XPATH, "//button[@type='submit']").click()

try:
    wait.until(EC.alert_is_present())
    driver.switch_to.alert.accept()
except:
    pass

wait.until(EC.presence_of_element_located((By.CLASS_NAME, "producto-card")))

#  LOGOUT ADMIN
time.sleep(2)
logout_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Cerrar Sesión')]")))
logout_btn.click()

#  REGISTRO CLIENTE
registro_link = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@href='/registro']")))
registro_link.click()
wait.until(EC.presence_of_element_located((By.ID, "nombre")))

numero2 = random.randint(1000, 2000)
usuario_cliente = f"Cliente{numero2}"
correo_cliente = f"cliente{numero2}@gmail.com"

escribir_lento(driver.find_element(By.ID, "nombre"), usuario_cliente)
escribir_lento(driver.find_element(By.ID, "direccion"), "Quito")
driver.find_element(By.ID, "fechaNacimiento").send_keys("25-11-2000")
escribir_lento(driver.find_element(By.ID, "correo"), correo_cliente)
escribir_lento(driver.find_element(By.ID, "password"), password)
rol = driver.find_element(By.ID, "rol")
rol.click()
rol.send_keys("CLIENTE")

driver.find_element(By.XPATH, "//button[@type='submit']").click()

try:
    wait.until(EC.alert_is_present())
    driver.switch_to.alert.accept()
except:
    pass

# LOGIN CLIENTE
login_link = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@href='/login']")))
login_link.click()
wait.until(EC.presence_of_element_located((By.ID, "usuario")))

escribir_lento(driver.find_element(By.ID, "usuario"), usuario_cliente)
escribir_lento(driver.find_element(By.ID, "password"), password)
driver.find_element(By.XPATH, "//button[@type='submit']").click()

#COMPRAR PRODUCTO
productos_link = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@href='/productos']")))
productos_link.click()
wait.until(EC.presence_of_element_located((By.CLASS_NAME, "producto-card")))

nombre_producto = nombre_producto_creado

boton_comprar = wait.until(
    EC.element_to_be_clickable((
        By.XPATH,
        f"//h3[contains(text(),'{nombre_producto}')]/ancestor::div[contains(@class,'producto-card')]//button[contains(@class,'buy-btn')]"
    ))
)
boton_comprar.click()
print("Añadido al carrito")

try:
    wait.until(EC.alert_is_present())
    driver.switch_to.alert.accept()
    print("Alerta de carrito aceptada")
except:
    print("No apareció alerta de carrito")

#  IR AL CARRITO
carrito_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".cart-button")))
carrito_btn.click()
wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

# PAGO
checkout_btn = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".checkout-btn")))

# Scroll al centro para evitar que el navbar lo tape
driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", checkout_btn)
time.sleep(1)

# Esperar que sea clickeable después del scroll
checkout_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".checkout-btn")))

try:
    checkout_btn.click()
except:
    # Si algo lo sigue bloqueando, forzar click con JS
    driver.execute_script("arguments[0].click();", checkout_btn)
try:
    wait.until(EC.alert_is_present())
    driver.switch_to.alert.accept()
    print("Alerta de pago aceptada")
except:
    print("No apareció alerta de pago")

time.sleep(2)

#  VOLVEMOS AL HOME
home_link = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".navbar-logo")))
home_link.click()

print("Flujo completado: carrito -> pago -> home")


driver.quit()