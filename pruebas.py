import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
from tqdm import tqdm
from time import sleep
import random

def setup_driver():
    """Inicializa y configura el driver de Selenium."""
    from webdriver_manager.chrome import ChromeDriverManager
    options = webdriver.ChromeOptions()
    options.add_argument('--disable-gpu')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-webgl')
    options.add_argument('--headless')  # Opcional, para ejecución en segundo plano
    driver = webdriver.Chrome(service=webdriver.chrome.service.Service(ChromeDriverManager().install()), options=options)
    return driver

def extract_text(element, default=None):
    """Extrae texto de un elemento de BeautifulSoup, devolviendo un valor por defecto si falla."""
    try:
        return element.get_text(strip=True)
    except AttributeError:
        return default

def parse_review_info(review_text):
    """Parsea la información de reseñas desde el texto."""
    try:
        parts = review_text.split()
        calificacion = float(parts[2].replace(',', '.'))  # Ajuste para manejar decimales
        cantidad_evaluaciones = int(parts[-2].replace('.', '').replace(',', ''))
        return calificacion, cantidad_evaluaciones
    except Exception as e:
        print(f"Error procesando las reseñas: {e}")
        return None, None

def parse_listing(driver, url, ids_filters, descriptions):
    """Extrae los detalles de un anuncio desde una URL."""
    try:
        driver.get(url)
        WebDriverWait(driver, 20).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        )
        soup = BeautifulSoup(driver.page_source, 'html.parser')

        # Extraer detalles básicos
        title = extract_text(soup.find('h1', {'data-testid': 'listing-title'}))  # Título del anuncio
        location_element = soup.select_one('[data-testid="listing-location"]')
        location = extract_text(location_element)

        if not location:
            with open("debug.html", "w", encoding="utf-8") as f:
                f.write(driver.page_source)
            print(f"HTML del anuncio guardado en debug.html para {url}")
            return None

        if not any(loc in location.lower() for loc in ["acapulco", "coyuca", "coyuca de benítez"]):
            print(f"Ubicación no válida para el anuncio {url}: {location}")
            return None

        price = extract_text(soup.find('div', {'data-testid': 'listing-price'}))  # Precio

        # Extraer detalles adicionales (max personas, habitaciones, camas, baños)
        details_section = soup.find_all('div', {'class': '_tqmy57'})
        details = {
            'max_personas': extract_text(details_section[0]) if len(details_section) > 0 else None,
            'habitaciones': extract_text(details_section[1]) if len(details_section) > 1 else None,
            'camas': extract_text(details_section[2]) if len(details_section) > 2 else None,
            'baños': extract_text(details_section[3]) if len(details_section) > 3 else None,
        }

        # Extraer detalles adicionales
        superhost = 'SI' if soup.find('span', {'class': '_1mhorg9'}) and 'Superanfitrión' in soup.find('span', {'class': '_1mhorg9'}).get_text() else 'NO'

        # Ratings
        ratings_section = soup.find_all('div', {'class': 'l1nqfsv9 atm_w6_1hnarqo dir dir-ltr'})
        categories = ['Limpieza', 'Veracidad', 'Llegada', 'Comunicación', 'Ubicación', 'Calidad-precio']
        ratings = {}
        for category, rating_element in zip(categories, ratings_section):
            ratings[category] = extract_text(rating_element.find('span', {'class': '_1hxyyw3'})) if rating_element else None

        # Tipo de hospedaje
        room_type = extract_text(soup.find('div', {'data-testid': 'room-type'}))  # Tipo de hospedaje

        # Calificaciones generales
        review_element = soup.find('span', {'class': '_17p6nbba'})  # Reseñas generales
        if review_element:
            review_text = extract_text(review_element)
            try:
                calificacion, cantidad_evaluaciones = parse_review_info(review_text)
            except ValueError:
                calificacion, cantidad_evaluaciones = None, None

        # Descripción
        description = descriptions.get(url, "No disponible")

        # Filtros adicionales
        reservacion_inmediata = 1 if soup.find('div', {'class': '_5kaapu'}) else 0
        llegada_autonoma = 1 if soup.find('div', {'class': '_1mxerhq'}) else 0
        cancelacion_gratuita = 1 if soup.find('div', {'class': '_11o89bi'}) else 0
        aceptan_mascotas = 1 if soup.find('div', {'class': '_zjunba'}) else 0

        return {
            'URL': url,
            'titulo': title,
            'Descripcion_alojamiento': description,
            'tipo_hospedaje': room_type,
            'Ubicacion': location,
            'precio': price,
            'max_personas': details['max_personas'],
            'habitaciones': details['habitaciones'],
            'camas': details['camas'],
            'baños': details['baños'],
            'super_anfitrion': superhost,
            'cantidad_evaluaciones': cantidad_evaluaciones,
            'rating_total': calificacion,
            **ratings,
            'Reservacion_Inmediata': reservacion_inmediata,
            'Llegada_Autonoma': llegada_autonoma,
            'Cancelacion_Gratuita': cancelacion_gratuita,
            'Aceptan_Mascotas': aceptan_mascotas
        }

    except Exception as e:
        print(f"Error procesando el anuncio {url}: {e}")
        return None

def scrape_listings(search_urls, ids_filters, descriptions):
    """Realiza el scraping de múltiples anuncios desde URLs de búsqueda."""
    driver = setup_driver()
    data = []

    for search_url in search_urls:
        driver.get(search_url)
        WebDriverWait(driver, 20).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        )
        soup = BeautifulSoup(driver.page_source, 'html.parser')

        # Encontrar URLs de los anuncios en la página
        listings = soup.find_all('a', {'href': True})
        listing_urls = [f"https://www.airbnb.com{a['href']}" for a in listings if '/rooms/' in a['href']]

        # Depuración: Imprimir las URLs extraídas
        print(f"Se encontraron {len(listing_urls)} anuncios en {search_url}")

        # Agregar lógica para recorrer múltiples páginas
        next_page = soup.find('a', {'aria-label': 'Siguiente'})
        while next_page:
            next_url = f"https://www.airbnb.com{next_page['href']}"
            driver.get(next_url)
            WebDriverWait(driver, 20).until(
                EC.presence_of_element_located((By.TAG_NAME, "body"))
            )
            soup = BeautifulSoup(driver.page_source, 'html.parser')
            listings = soup.find_all('a', {'href': True})
            listing_urls.extend([f"https://www.airbnb.com{a['href']}" for a in listings if '/rooms/' in a['href']])
            next_page = soup.find('a', {'aria-label': 'Siguiente'})

        for url in tqdm(list(set(listing_urls)), desc="Procesando anuncios"):
            details = parse_listing(driver, url, ids_filters, descriptions)
            if details:
                data.append(details)
            sleep(random.uniform(2, 5))  # Espera aleatoria para evitar bloqueos

    driver.quit()

    if not data:
        print("No se encontraron datos para guardar.")
        return pd.DataFrame()

    return pd.DataFrame(data)

# Uso del scraping
if __name__ == "__main__":
    search_urls = [
        "https://www.airbnb.com/s/Acapulco/homes",
        "https://www.airbnb.com/s/Coyuca-de-Benítez/homes"
    ]
    ids_por_filtro = {
        'Reservacion_Inmediata': [...],
        'Llegada_Autonoma': [...],
        'Cancelacion_Gratuita': [...],
        'Aceptan_Mascotas': [...]
    }
    descripciones_combinadas = {url: "Descripción" for url in search_urls}  # Diccionario de descripciones

    df_anuncios = scrape_listings(search_urls, ids_filters=ids_por_filtro, descriptions=descripciones_combinadas)
    if not df_anuncios.empty:
        df_anuncios.to_csv('Hospedajes_ACA.csv', index=False, encoding="utf-8-sig")
        print("Scraping completado y datos guardados.")
    else:
        print("No se encontraron datos para guardar.")