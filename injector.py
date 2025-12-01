import csv
import time
import random
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

import string

# Configuration
TARGET_URL = "https://smartkey.xerticas.com/cloudkey/a/unal-edu-co/user/login-namespace-unal-edu-co/"
DATA_FILE = "data_sample.csv"
NUM_RECORDS = 2000  # Número de registros a generar

# XPaths provided by user
USERNAME_XPATH = '//*[@id="username"]'
PASSWORD_XPATH = '//*[@id="password"]'

def setup_driver():
    """Configura el WebDriver de Chrome."""
    options = webdriver.ChromeOptions()
    # options.add_argument("--headless") # Descomentar para ejecutar en modo headless
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    return driver

def generate_random_string(length, chars):
    """Genera una cadena aleatoria de longitud fija."""
    return ''.join(random.choice(chars) for _ in range(length))

def generate_data(filename, count):
    """Genera un archivo CSV con usuarios aleatorios (solo letras) y contraseñas."""
    print(f"Generando {count} registros aleatorios en {filename}...")
    with open(filename, mode='w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['username', 'password']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        
        for _ in range(count):
            # Usuario: Solo letras, longitud 5-12
            u_len = random.randint(5, 12)
            username = generate_random_string(u_len, string.ascii_lowercase)
            
            # Contraseña: Alfanumérica + símbolos, longitud 8-16
            p_len = random.randint(8, 16)
            password = generate_random_string(p_len, string.ascii_letters + string.digits + "!@#$%^&*")
            
            writer.writerow({'username': username, 'password': password})
    print("Generación de datos completada.")

def inject_data(driver, username, password):
    """Inyecta usuario y contraseña en la página."""
    try:
        # Navegar a la página (recarga para cada usuario)
        driver.get(TARGET_URL)
        # Esperar a que cargue y parezca humano
        time.sleep(random.uniform(2.0, 4.0))
        
        # Esperar a que los elementos estén presentes
        wait = WebDriverWait(driver, 10)
        username_field = wait.until(EC.presence_of_element_located((By.XPATH, USERNAME_XPATH)))
        password_field = wait.until(EC.presence_of_element_located((By.XPATH, PASSWORD_XPATH)))
        
        # Limpiar campos por si acaso
        username_field.clear()
        password_field.clear()
        
        # Ingresar datos
        print(f"Inyectando: {username} / {'*' * len(password)}")
        username_field.send_keys(username)
        password_field.send_keys(password)
        
        # Enviar el formulario
        password_field.send_keys(Keys.RETURN)
        
        # Esperar un poco para asegurar que el envío ocurra antes de la siguiente iteración
        time.sleep(random.uniform(3.0, 7.0)) 
        
    except Exception as e:
        print(f"Error inyectando datos para {username}: {e}")

def main():
    print("¡Que viva la universidad pública y la Universidad Nacional de Colombia!")
    print("Att desde Medellín")
    print("-" * 50)

    # Generar datos frescos antes de empezar
    generate_data(DATA_FILE, NUM_RECORDS)
    
    driver = setup_driver()
    try:
        with open(DATA_FILE, mode='r', newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                username = row.get('username')
                password = row.get('password')
                
                if username and password:
                    inject_data(driver, username, password)
                else:
                    print("Saltando fila inválida:", row)
                    
    except FileNotFoundError:
        print(f"Error: Archivo {DATA_FILE} no encontrado.")
    except KeyboardInterrupt:
        print("\nProceso detenido por el usuario.")
    finally:
        print("Cerrando navegador...")
        driver.quit()

if __name__ == "__main__":
    main()
