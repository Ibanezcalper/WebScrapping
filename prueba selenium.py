import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
from tqdm import tqdm
from time import sleep
import random

def setup_driver():
    """Inicializa y configura el driver de Selenium."""
    options = webdriver.ChromeOptions()
    options.add_argument('--disable-gpu')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-web-security')
    options.add_argument('--start-maximized')
    driver = webdriver.Chrome(options=options)
    return driver

def extract_text(element, default=None):
    """Extrae texto de un elemento BeautifulSoup."""
    try:
        return element.get_text(strip=True)
    except AttributeError:
        return default

def parse_listing(driver, url):
    """Extrae los detalles de un anuncio desde una URL."""
    try:
        driver.get(url)
        WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        soup = BeautifulSoup(driver.page_source, 'html.parser')

        # Título y ubicación
        title = extract_text(soup.find('h1'))
        location = extract_text(soup.find('h2'))

        # Precio y unidad
        price_section = soup.find('span', {'class': '_tyxjp1'})
        if price_section:
            price_text = extract_text(price_section)
            price, price_unit = price_text.split(' ', 1) if ' ' in price_text else (price_text, None)
        else:
            price, price_unit = None, None

        # Detalles del alojamiento
        details_section = soup.find('ol')
        details = details_section.find_all('li') if details_section else []
        guests, bedrooms, beds, bathrooms = (extract_text(detail) for detail in details[:4])

        # Calificación general y evaluaciones
        rating_section = soup.find('div', {'class': '_1p3joamp'})
        if rating_section:
            average_rating = extract_text(rating_section.find('span'))
            reviews_count = extract_text(rating_section.find('div'))
        else:
            average_rating, reviews_count = None, None

        # Calificaciones por categoría
        category_ratings = {}
        rating_divs = soup.find_all('div', {'class': '_bgq2leu'})
        categories = ['Calificación general', 'Limpieza', 'Veracidad', 'Llegada', 'Comunicación', 'Ubicación', 'Calidad-precio']
        for category, rating_div in zip(categories, rating_divs):
            category_ratings[category] = extract_text(rating_div.find('span'))

        # Coordenadas
        map_link = soup.find('a', {'href': True, 'aria-label': 'Mapa'})
        latitude, longitude = None, None
        if map_link:
            map_url = map_link['href']
            if 'maps.google.com' in map_url:
                lat_lon = map_url.split('ll=')[-1].split('&')[0].split(',')
                latitude, longitude = lat_lon if len(lat_lon) == 2 else (None, None)

        return {
            "h1": title,
            "h2": location,
            "guests": guests,
            "bedrooms": bedrooms,
            "beds": beds,
            "bathrooms": bathrooms,
            "seller_average_rating": average_rating,
            "seller_reviews_count": reviews_count,
            "price": price,
            "price_unit": price_unit,
            **category_ratings,
            "latitude": latitude,
            "longitude": longitude
        }

    except Exception as e:
        print(f"Error procesando el anuncio {url}: {e}")
        return None

def scrape_listings(search_urls):
    """Realiza el scraping de múltiples anuncios desde URLs de búsqueda."""
    driver = setup_driver()
    data = []

    for search_url in search_urls:
        driver.get(search_url)
        WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        soup = BeautifulSoup(driver.page_source, 'html.parser')

        # Extraer URLs de los anuncios
        listing_links = [
            f"https://www.airbnb.com{a['href']}"
            for a in soup.find_all('a', {'href': True})
            if '/rooms/' in a['href']
        ]

        for url in tqdm(list(set(listing_links)), desc="Procesando anuncios"):
            details = parse_listing(driver, url)
            if details:
                data.append(details)
            sleep(random.uniform(2, 5))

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

    df = scrape_listings(search_urls)
    if not df.empty:
        df.to_csv('airbnb_listings.csv', index=False, encoding='utf-8-sig')
        print("Scraping completado y datos guardados.")
    else:
        print("No se encontraron datos para guardar.")