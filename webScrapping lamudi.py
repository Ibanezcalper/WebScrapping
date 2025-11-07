import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
from tqdm import tqdm
import random

# Configuración del driver
def setup_driver():
    options = webdriver.ChromeOptions()
    options.add_argument('--disable-webgl')
    options.add_argument('--enable-unsafe-swiftshader')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-gpu')
    options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36"
    )
    options.add_argument('--disable-blink-features=AutomationControlled')  # Oculta detección de Selenium
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    return driver

# Función para limpieza de datos
def clean_data(value, to_remove=None):
    if value and to_remove:
        for item in to_remove:
            value = value.replace(item, "")
    return value.strip() if value else None

# Función para extraer información de un anuncio
def extract_listing_info(posting):
    def safe_find(by, value, attribute=None):
        try:
            element = posting.find_element(by, value)
            return element.get_attribute(attribute) if attribute else element.text
        except NoSuchElementException:
            return None

    return {
        "titulo": safe_find(By.CSS_SELECTOR, '[data-testid="title"]'),
        "ubicacion": safe_find(By.CSS_SELECTOR, '[data-testid="location"]'),
        "precio": clean_data(safe_find(By.CSS_SELECTOR, '[data-testid="price"]'), ["MXN", "$"]),
        "super_anfitrion": 1 if safe_find(By.CLASS_NAME, 'superhost-badge') else 0,
        "max_personas": safe_find(By.CSS_SELECTOR, 'div.details-container:nth-child(1)'),
        "habitaciones": safe_find(By.CSS_SELECTOR, 'div.details-container:nth-child(2)'),
        "camas": safe_find(By.CSS_SELECTOR, 'div.details-container:nth-child(3)'),
        "baños": safe_find(By.CSS_SELECTOR, 'div.details-container:nth-child(4)'),
        "rating_limpieza": safe_find(By.CSS_SELECTOR, 'div.ratings-container:nth-child(1) .rating-value'),
        "rating_veracidad": safe_find(By.CSS_SELECTOR, 'div.ratings-container:nth-child(2) .rating-value'),
        "rating_llegada": safe_find(By.CSS_SELECTOR, 'div.ratings-container:nth-child(3) .rating-value'),
        "rating_comunicacion": safe_find(By.CSS_SELECTOR, 'div.ratings-container:nth-child(4) .rating-value'),
        "rating_ubicacion": safe_find(By.CSS_SELECTOR, 'div.ratings-container:nth-child(5) .rating-value'),
        "rating_calidad_precio": safe_find(By.CSS_SELECTOR, 'div.ratings-container:nth-child(6) .rating-value'),
        "link": safe_find(By.CSS_SELECTOR, 'a[href]', attribute='href'),
        "reservacion_inmediata": 1 if safe_find(By.CLASS_NAME, 'instant-book') else 0,
        "llegada_autonoma": 1 if safe_find(By.CLASS_NAME, 'self-check-in') else 0,
        "cancelacion_gratuita": 1 if safe_find(By.CLASS_NAME, 'free-cancellation') else 0,
        "aceptan_mascotas": 1 if safe_find(By.CLASS_NAME, 'pet-friendly') else 0,
    }

# Proceso de scraping
def scrape_listings(search_urls):
    driver = setup_driver()
    all_listings = []

    for search_url in search_urls:
        print(f"Accediendo a: {search_url}")
        driver.get(search_url)
        time.sleep(5)  # Espera para cargar la página completamente

        try:
            WebDriverWait(driver, 30).until(
                EC.presence_of_all_elements_located((By.CSS_SELECTOR, '[data-testid="listing-card"]'))
            )
            postings = driver.find_elements(By.CSS_SELECTOR, '[data-testid="listing-card"]')
            print(f"Encontrados {len(postings)} anuncios en {search_url}")
            for posting in tqdm(postings, desc="Procesando anuncios"):
                listing_info = extract_listing_info(posting)
                all_listings.append(listing_info)
                time.sleep(random.uniform(1, 3))
        except TimeoutException:
            print(f"Error: La página {search_url} no cargó correctamente.")
            continue

    driver.quit()
    return pd.DataFrame(all_listings)

# Uso del scraping
if __name__ == "__main__":
    search_urls = [
        "https://www.airbnb.com/s/Acapulco/homes",
        "https://www.airbnb.com/s/Coyuca-de-Benítez/homes"
    ]

    df_listings = scrape_listings(search_urls)
    if not df_listings.empty:
        df_listings.to_csv('Hospedajes_ACA.csv', index=False, encoding='utf-8-sig')
        print("Scraping completado y datos guardados.")
    else:
        print("No se encontraron datos para guardar.")
