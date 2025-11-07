# Librerías
import time
from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
from bs4 import BeautifulSoup as bs
import random
from tqdm import tqdm

# Configurar opciones de Chrome
opts = Options()
opts.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.6312.105 Safari/537.36")

# Función para configurar el driver de Selenium
def configurar_driver():
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=opts
    )
    return driver

# Función para obtener IDs y descripciones de los anuncios
def obtener_ids_y_descripciones(driver):
    WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, '[data-testid="listing-card-title"]'))
    )
    anuncios = driver.find_elements(By.CSS_SELECTOR, '[data-testid="listing-card-title"]')
    ids = []
    descripciones = []
    for anuncio in anuncios:
        try:
            # Título del anuncio
            descripcion = anuncio.text

            # ID del anuncio (extraído del atributo href del contenedor <a>)
            url = anuncio.find_element(By.XPATH, "./ancestor::a").get_attribute("href")
            id_anuncio = url.split('/')[-1].split('?')[0]

            ids.append(id_anuncio)
            descripciones.append(descripcion)
        except Exception as e:
            print(f"Error al procesar un anuncio: {e}")
    return ids, descripciones

# Función para pasar a la siguiente página
def ir_a_siguiente_pagina(driver):
    try:
        next_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, 'a[aria-label="Siguiente"]'))
        )
        next_button.click()
        sleep(random.uniform(3, 6))  # Espera aleatoria para cargar la página
        return True
    except Exception as e:
        print(f"No se pudo ir a la siguiente página: {e}")
        return False

# Obtener IDs y descripciones de todas las páginas
def obtener_todos_los_ids_y_descripciones(driver, url):
    driver.get(url)
    sleep(random.uniform(5, 8))
    ids = []
    descripciones = []
    while True:
        new_ids, new_descripciones = obtener_ids_y_descripciones(driver)
        ids.extend(new_ids)
        descripciones.extend(new_descripciones)
        if not ir_a_siguiente_pagina(driver):
            break
    return ids, descripciones

# Función para extraer detalles del anuncio
def extraer_detalles_anuncio(driver, id, ids_por_filtro, descripciones_combinadas):
    url = f'https://www.airbnb.com/rooms/{id}?check_in=2024-10-01&check_out=2024-10-03&adults=1'
    driver.get(url)
    sleep(random.uniform(5, 10))

    soup = bs(driver.page_source, 'lxml')

    # Extraer título
    try:
        titulo = soup.select_one('[data-testid="title"]').text
    except Exception as e:
        titulo = None
        print(f"Error al extraer título para {id}: {e}")

    # Extraer ubicación
    try:
        ubicacion = soup.select_one('[data-testid="location"]').text.strip()
    except Exception as e:
        ubicacion = None
        print(f"Error al extraer ubicación para {id}: {e}")

    # Extraer precio
    try:
        precio = soup.select_one('[data-testid="price"]').text.strip()
    except Exception as e:
        precio = None
        print(f"Error al extraer precio para {id}: {e}")

    # Extraer calificaciones
    try:
        rating_total = soup.select_one('[data-testid="rating"]').text.strip()
    except Exception as e:
        rating_total = None
        print(f"Error al extraer calificación para {id}: {e}")

    # Otros detalles como máximo de personas, habitaciones, camas y baños
    try:
        detalles = soup.select('[data-testid="amenity"]')
        max_personas = next((det.text for det in detalles if 'huéspedes' in det.text), None)
        habitaciones = next((det.text for det in detalles if 'habitación' in det.text), None)
        camas = next((det.text for det in detalles if 'cama' in det.text), None)
        baños = next((det.text for det in detalles if 'baño' in det.text), None)
    except Exception as e:
        max_personas = habitaciones = camas = baños = None
        print(f"Error al extraer detalles para {id}: {e}")

    descripcion_alojamiento = descripciones_combinadas[ids_combinados.index(id)]

    return {
        'ID': id,
        'titulo': titulo,
        'Descripcion_alojamiento': descripcion_alojamiento,
        'Ubicacion': ubicacion,
        'precio': precio,
        'rating_total': rating_total,
        'max_personas': max_personas,
        'habitaciones': habitaciones,
        'camas': camas,
        'baños': baños,
        'Reservacion_Inmediata': 1 if id in ids_por_filtro['Reservacion_Inmediata'] else 0,
        'Llegada_Autonoma': 1 if id in ids_por_filtro['Llegada_Autonoma'] else 0,
        'Cancelacion_Gratuita': 1 if id in ids_por_filtro['Cancelacion_Gratuita'] else 0,
        'Aceptan_Mascotas': 1 if id in ids_por_filtro['Aceptan_Mascotas'] else 0
    }

# Inicializar driver y obtener datos
driver = configurar_driver()
base_url = 'https://es.airbnb.com/s/Acapulco/homes'
ids_combinados, descripciones_combinadas = obtener_todos_los_ids_y_descripciones(driver, base_url)

# Extraer detalles de cada anuncio
anuncios = []
for id in tqdm(ids_combinados, desc="Procesando IDs"):
    try:
        detalles = extraer_detalles_anuncio(driver, id, {}, descripciones_combinadas)
        anuncios.append(detalles)
        sleep(random.uniform(2, 4))  # Espera aleatoria para evitar bloqueo
    except Exception as e:
        print(f"Error al procesar el anuncio con ID {id}: {e}")

# Guardar resultados
driver.quit()
df_anuncios = pd.DataFrame(anuncios)
df_anuncios.to_csv('anuncios_airbnb.csv', index=False, encoding='utf-8-sig')