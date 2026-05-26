# Documentación del repositorio de web scraping para bienes raíces y alojamientos

## Descripción general
Este repositorio contiene una colección de scripts en Python diseñados para extraer información detallada de plataformas de alojamiento y bienes raíces, tales como Airbnb y Lamudi. El propósito principal es recopilar datos estructurados sobre precios, ubicaciones, características de los alojamientos, calificaciones y otros detalles relevantes para su posterior análisis.

## Qué problema resuelve
La recolección manual de datos en plataformas inmobiliarias y de alojamiento es una tarea lenta y propensa a errores. Este proyecto automatiza la extracción de cientos o miles de anuncios, permitiendo a analistas de datos, investigadores de mercado o inversores obtener un panorama completo y actualizado de la oferta en ubicaciones específicas.

## Casos de uso específicos
- Análisis de mercado inmobiliario para determinar precios promedio en una zona.
- Monitoreo de la competencia para anfitriones y administradores de propiedades.
- Recopilación de datos históricos para modelos de predicción de precios.
- Identificación de oportunidades de inversión en propiedades rentables.

## Cuándo usarlo
Debe utilizar este conjunto de herramientas cuando requiera extraer datos masivos de listados de propiedades, comparativas de precios, disponibilidad y características de las plataformas soportadas en un formato estructurado como CSV o DataFrames de Pandas, en lugar de navegar manualmente por los sitios web.

## Tecnologías utilizadas
El proyecto está desarrollado en Python y emplea las siguientes librerías principales:
- Selenium: Para la automatización del navegador y la interacción con páginas dinámicas cargadas con JavaScript.
- BeautifulSoup (bs4): Para el análisis y extracción eficiente de datos del código HTML.
- Pandas: Para la estructuración, limpieza y almacenamiento de la información extraída.
- Webdriver Manager: Para la gestión automática de los controladores del navegador.
- Tqdm: Para visualizar barras de progreso durante la extracción masiva de datos.

## Cómo se usa
1. Clone este repositorio en su entorno local.
2. Asegúrese de tener Python instalado junto con el navegador Google Chrome.
3. Instale las dependencias necesarias mediante el comando de instalación de paquetes de Python (pip install selenium beautifulsoup4 pandas webdriver-manager tqdm).
4. Ejecute el script correspondiente a la plataforma que desea explorar, por ejemplo, el archivo de extracción de Airbnb.
5. Los scripts iniciarán un navegador automatizado, navegarán por las páginas especificadas y generarán un archivo con los datos estructurados al finalizar.

## Estructura de archivos
El repositorio incluye múltiples scripts adaptados a diferentes necesidades y plataformas, tales como las versiones específicas para distintas ubicaciones geográficas y las pruebas de funcionamiento de las librerías de extracción.
