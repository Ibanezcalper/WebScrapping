import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import pandas as pd
import time

# Configuración del driver
options = uc.ChromeOptions()
options.add_argument('--no-sandbox')
options.add_argument('--disable-gpu')
options.add_argument('--disable-webgl')
options.add_argument('--enable-unsafe-swiftshader')
options.add_argument('--disable-blink-features=AutomationControlled')
options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36"
)

driver = uc.Chrome(options=options)

# Lista de URLs proporcionadas
urls = [
    "https://www.airbnb.mx/s/Acapulco-de-Juárez--Guerrero--México/homes?tab_id=home_tab&refinement_paths%5B%5D=%2Fhomes&query=Acapulco%20de%20Juárez%2C%20Guerrero%2C%20México&place_id=ChIJyVDOroVXyoUR46SQivfYAZg&flexible_trip_lengths%5B%5D=one_week&monthly_start_date=2025-01-01&monthly_length=3&monthly_end_date=2025-04-01&search_mode=regular_search&price_filter_input_type=0&channel=EXPLORE&search_type=unknown&price_filter_num_nights=5&federated_search_session_id=a6731ba6-ac22-4686-8bfb-229beef29f97&pagination_search=true&cursor=eyJzZWN0aW9uX29mZnNldCI6MCwiaXRlbXNfb2Zmc2V0IjowLCJ2ZXJzaW9uIjoxfQ%3D%3D",
    "https://www.airbnb.mx/s/Acapulco-de-Juárez--Guerrero--México/homes?tab_id=home_tab&refinement_paths%5B%5D=%2Fhomes&query=Acapulco%20de%20Juárez%2C%20Guerrero%2C%20México&place_id=ChIJyVDOroVXyoUR46SQivfYAZg&flexible_trip_lengths%5B%5D=one_week&monthly_start_date=2025-01-01&monthly_length=3&monthly_end_date=2025-04-01&search_mode=regular_search&price_filter_input_type=0&channel=EXPLORE&search_type=unknown&price_filter_num_nights=5&federated_search_session_id=a6731ba6-ac22-4686-8bfb-229beef29f97&pagination_search=true&cursor=eyJzZWN0aW9uX29mZnNldCI6MCwiaXRlbXNfb2Zmc2V0IjoxOCwidmVyc2lvbiI6MX0%3D",
    #"https://www.airbnb.mx/s/Acapulco-de-Juárez--Guerrero--México/homes?tab_id=home_tab&refinement_paths%5B%5D=%2Fhomes&query=Acapulco%20de%20Juárez%2C%20Guerrero%2C%20México&place_id=ChIJyVDOroVXyoUR46SQivfYAZg&flexible_trip_lengths%5B%5D=one_week&monthly_start_date=2025-01-01&monthly_length=3&monthly_end_date=2025-04-01&search_mode=regular_search&price_filter_input_type=0&channel=EXPLORE&search_type=unknown&price_filter_num_nights=5&federated_search_session_id=a6731ba6-ac22-4686-8bfb-229beef29f97&pagination_search=true&cursor=eyJzZWN0aW9uX29mZnNldCI6MCwiaXRlbXNfb2Zmc2V0IjozNiwidmVyc2lvbiI6MX0%3D",
    #"https://www.airbnb.mx/s/Acapulco-de-Juárez--Guerrero--México/homes?tab_id=home_tab&refinement_paths%5B%5D=%2Fhomes&query=Acapulco%20de%20Juárez%2C%20Guerrero%2C%20México&place_id=ChIJyVDOroVXyoUR46SQivfYAZg&flexible_trip_lengths%5B%5D=one_week&monthly_start_date=2025-01-01&monthly_length=3&monthly_end_date=2025-04-01&search_mode=regular_search&price_filter_input_type=0&channel=EXPLORE&search_type=unknown&price_filter_num_nights=5&federated_search_session_id=a6731ba6-ac22-4686-8bfb-229beef29f97&pagination_search=true&cursor=eyJzZWN0aW9uX29mZnNldCI6MCwiaXRlbXNfb2Zmc2V0Ijo1NCwidmVyc2lvbiI6MX0%3D",
    #"https://www.airbnb.mx/s/Acapulco-de-Juárez--Guerrero--México/homes?tab_id=home_tab&refinement_paths%5B%5D=%2Fhomes&query=Acapulco%20de%20Juárez%2C%20Guerrero%2C%20México&place_id=ChIJyVDOroVXyoUR46SQivfYAZg&flexible_trip_lengths%5B%5D=one_week&monthly_start_date=2025-01-01&monthly_length=3&monthly_end_date=2025-04-01&search_mode=regular_search&price_filter_input_type=0&channel=EXPLORE&search_type=unknown&price_filter_num_nights=5&federated_search_session_id=a6731ba6-ac22-4686-8bfb-229beef29f97&pagination_search=true&cursor=eyJzZWN0aW9uX29mZnNldCI6MCwiaXRlbXNfb2Zmc2V0Ijo3MiwidmVyc2lvbiI6MX0%3D",
    #"https://www.airbnb.mx/s/Acapulco-de-Juárez--Guerrero--México/homes?tab_id=home_tab&refinement_paths%5B%5D=%2Fhomes&query=Acapulco%20de%20Juárez%2C%20Guerrero%2C%20México&place_id=ChIJyVDOroVXyoUR46SQivfYAZg&flexible_trip_lengths%5B%5D=one_week&monthly_start_date=2025-01-01&monthly_length=3&monthly_end_date=2025-04-01&search_mode=regular_search&price_filter_input_type=0&channel=EXPLORE&search_type=unknown&price_filter_num_nights=5&federated_search_session_id=a6731ba6-ac22-4686-8bfb-229beef29f97&pagination_search=true&cursor=eyJzZWN0aW9uX29mZnNldCI6MCwiaXRlbXNfb2Zmc2V0Ijo5MCwidmVyc2lvbiI6MX0%3D",
    #"https://www.airbnb.mx/s/Acapulco-de-Juárez--Guerrero--México/homes?tab_id=home_tab&refinement_paths%5B%5D=%2Fhomes&query=Acapulco%20de%20Juárez%2C%20Guerrero%2C%20México&place_id=ChIJyVDOroVXyoUR46SQivfYAZg&flexible_trip_lengths%5B%5D=one_week&monthly_start_date=2025-01-01&monthly_length=3&monthly_end_date=2025-04-01&search_mode=regular_search&price_filter_input_type=0&channel=EXPLORE&search_type=unknown&price_filter_num_nights=5&federated_search_session_id=a6731ba6-ac22-4686-8bfb-229beef29f97&pagination_search=true&cursor=eyJzZWN0aW9uX29mZnNldCI6MCwiaXRlbXNfb2Zmc2V0IjoxMDgsInZlcnNpb24iOjF9",
    #"https://www.airbnb.mx/s/Acapulco-de-Juárez--Guerrero--México/homes?tab_id=home_tab&refinement_paths%5B%5D=%2Fhomes&query=Acapulco%20de%20Juárez%2C%20Guerrero%2C%20México&place_id=ChIJyVDOroVXyoUR46SQivfYAZg&flexible_trip_lengths%5B%5D=one_week&monthly_start_date=2025-01-01&monthly_length=3&monthly_end_date=2025-04-01&search_mode=regular_search&price_filter_input_type=0&channel=EXPLORE&search_type=unknown&price_filter_num_nights=5&federated_search_session_id=a6731ba6-ac22-4686-8bfb-229beef29f97&pagination_search=true&cursor=eyJzZWN0aW9uX29mZnNldCI6MCwiaXRlbXNfb2Zmc2V0IjoxMjYsInZlcnNpb24iOjF9",
    #"https://www.airbnb.mx/s/Acapulco-de-Juárez--Guerrero--México/homes?tab_id=home_tab&refinement_paths%5B%5D=%2Fhomes&query=Acapulco%20de%20Juárez%2C%20Guerrero%2C%20México&place_id=ChIJyVDOroVXyoUR46SQivfYAZg&flexible_trip_lengths%5B%5D=one_week&monthly_start_date=2025-01-01&monthly_length=3&monthly_end_date=2025-04-01&search_mode=regular_search&price_filter_input_type=0&channel=EXPLORE&search_type=unknown&price_filter_num_nights=5&federated_search_session_id=a6731ba6-ac22-4686-8bfb-229beef29f97&pagination_search=true&cursor=eyJzZWN0aW9uX29mZnNldCI6MCwiaXRlbXNfb2Zmc2V0IjoxNDQsInZlcnNpb24iOjF9",
    #"https://www.airbnb.mx/s/Acapulco-de-Juárez--Guerrero--México/homes?tab_id=home_tab&refinement_paths%5B%5D=%2Fhomes&query=Acapulco%20de%20Juárez%2C%20Guerrero%2C%20México&place_id=ChIJyVDOroVXyoUR46SQivfYAZg&flexible_trip_lengths%5B%5D=one_week&monthly_start_date=2025-01-01&monthly_length=3&monthly_end_date=2025-04-01&search_mode=regular_search&price_filter_input_type=0&channel=EXPLORE&search_type=unknown&price_filter_num_nights=5&federated_search_session_id=a6731ba6-ac22-4686-8bfb-229beef29f97&pagination_search=true&cursor=eyJzZWN0aW9uX29mZnNldCI6MCwiaXRlbXNfb2Zmc2V0IjoxNjIsInZlcnNpb24iOjF9",
    #"https://www.airbnb.mx/s/Acapulco-de-Juárez--Guerrero--México/homes?tab_id=home_tab&refinement_paths%5B%5D=%2Fhomes&query=Acapulco%20de%20Juárez%2C%20Guerrero%2C%20México&place_id=ChIJyVDOroVXyoUR46SQivfYAZg&flexible_trip_lengths%5B%5D=one_week&monthly_start_date=2025-01-01&monthly_length=3&monthly_end_date=2025-04-01&search_mode=regular_search&price_filter_input_type=0&channel=EXPLORE&search_type=unknown&price_filter_num_nights=5&federated_search_session_id=a6731ba6-ac22-4686-8bfb-229beef29f97&pagination_search=true&cursor=eyJzZWN0aW9uX29mZnNldCI6MCwiaXRlbXNfb2Zmc2V0IjoxODAsInZlcnNpb24iOjF9",
    #"https://www.airbnb.mx/s/Acapulco-de-Juárez--Guerrero--México/homes?tab_id=home_tab&refinement_paths%5B%5D=%2Fhomes&query=Acapulco%20de%20Juárez%2C%20Guerrero%2C%20México&place_id=ChIJyVDOroVXyoUR46SQivfYAZg&flexible_trip_lengths%5B%5D=one_week&monthly_start_date=2025-01-01&monthly_length=3&monthly_end_date=2025-04-01&search_mode=regular_search&price_filter_input_type=0&channel=EXPLORE&search_type=unknown&price_filter_num_nights=5&federated_search_session_id=a6731ba6-ac22-4686-8bfb-229beef29f97&pagination_search=true&cursor=eyJzZWN0aW9uX29mZnNldCI6MCwiaXRlbXNfb2Zmc2V0IjoxOTgsInZlcnNpb24iOjF9",
    #"https://www.airbnb.mx/s/Acapulco-de-Juárez--Guerrero--México/homes?tab_id=home_tab&refinement_paths%5B%5D=%2Fhomes&query=Acapulco%20de%20Juárez%2C%20Guerrero%2C%20México&place_id=ChIJyVDOroVXyoUR46SQivfYAZg&flexible_trip_lengths%5B%5D=one_week&monthly_start_date=2025-01-01&monthly_length=3&monthly_end_date=2025-04-01&search_mode=regular_search&price_filter_input_type=0&channel=EXPLORE&search_type=unknown&price_filter_num_nights=5&federated_search_session_id=a6731ba6-ac22-4686-8bfb-229beef29f97&pagination_search=true&cursor=eyJzZWN0aW9uX29mZnNldCI6MCwiaXRlbXNfb2Zmc2V0IjoyMTYsInZlcnNpb24iOjF9",
    #"https://www.airbnb.mx/s/Acapulco-de-Juárez--Guerrero--México/homes?tab_id=home_tab&refinement_paths%5B%5D=%2Fhomes&query=Acapulco%20de%20Juárez%2C%20Guerrero%2C%20México&place_id=ChIJyVDOroVXyoUR46SQivfYAZg&flexible_trip_lengths%5B%5D=one_week&monthly_start_date=2025-01-01&monthly_length=3&monthly_end_date=2025-04-01&search_mode=regular_search&price_filter_input_type=0&channel=EXPLORE&search_type=unknown&price_filter_num_nights=5&federated_search_session_id=a6731ba6-ac22-4686-8bfb-229beef29f97&pagination_search=true&cursor=eyJzZWN0aW9uX29mZnNldCI6MCwiaXRlbXNfb2Zmc2V0IjoyMzQsInZlcnNpb24iOjF9",
    #"https://www.airbnb.mx/s/Acapulco-de-Juárez--Guerrero--México/homes?tab_id=home_tab&refinement_paths%5B%5D=%2Fhomes&query=Acapulco%20de%20Juárez%2C%20Guerrero%2C%20México&place_id=ChIJyVDOroVXyoUR46SQivfYAZg&flexible_trip_lengths%5B%5D=one_week&monthly_start_date=2025-01-01&monthly_length=3&monthly_end_date=2025-04-01&search_mode=regular_search&price_filter_input_type=0&channel=EXPLORE&search_type=unknown&price_filter_num_nights=5&federated_search_session_id=a6731ba6-ac22-4686-8bfb-229beef29f97&pagination_search=true&cursor=eyJzZWN0aW9uX29mZnNldCI6MCwiaXRlbXNfb2Zmc2V0IjoyNTIsInZlcnNpb24iOjF9"
]

# Función para extraer información de cada propiedad
def extract_property_info(posting):
    def safe_find(by, value, attribute=None):
        try:
            element = posting.find_element(by, value)
            return element.get_attribute(attribute) if attribute else element.text
        except NoSuchElementException:
            return None

    return {
        "nombre": safe_find(By.CSS_SELECTOR, 'div[data-testid="listing-card-title"]'),
        "descripcion": safe_find(By.CSS_SELECTOR, 'span[data-testid="listing-card-name"]'),
        "precio": safe_find(By.CSS_SELECTOR, 'span[data-testid="price"]'),
        "camas": safe_find(By.CSS_SELECTOR, 'span[data-testid="bed-info"]'),
        "fechas_disponibles": safe_find(By.CSS_SELECTOR, 'span[data-testid="date-info"]'),
        "calificacion": safe_find(By.CSS_SELECTOR, 'span[data-testid="rating"]'),
        "enlace": safe_find(By.CSS_SELECTOR, 'a.rfexzly', attribute='href'),
    }

# Proceso de scraping
all_properties = []

for url in urls:
    print(f"Accediendo a: {url}")
    driver.get(url)
    time.sleep(10)  # Espera suficiente para cargar contenido dinámico

    try:
        WebDriverWait(driver, 60).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, 'div[data-testid="property-card"]'))
        )
        postings = driver.find_elements(By.CSS_SELECTOR, 'div[data-testid="property-card"]')
        print(f"Encontrados {len(postings)} anuncios en la página")
        for posting in postings:
            property_info = extract_property_info(posting)
            print(f"Datos extraídos: {property_info}")
            all_properties.append(property_info)
    except TimeoutException:
        print(f"Error al cargar la página: {url}")
        continue

driver.quit()

# Guardar en CSV
if all_properties:
    df = pd.DataFrame(all_properties)
    df.to_csv('airbnb_propiedades_acapulco.csv', index=False, encoding='utf-8-sig')
    print("Datos guardados en 'airbnb_propiedades_acapulco.csv'")
else:
    print("No se extrajeron datos. Verifica los selectores o el HTML de la página.")
