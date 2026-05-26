# Real estate and accommodation web scraping repository documentation

## General description
This repository contains a collection of Python scripts designed to extract detailed information from accommodation and real estate platforms, such as Airbnb and Lamudi. The main purpose is to collect structured data on prices, locations, property features, ratings, and other relevant details for further analysis.

## What problem it solves
Manual data collection on real estate and accommodation platforms is a slow and error-prone task. This project automates the extraction of hundreds or thousands of listings, allowing data analysts, market researchers, or investors to obtain a comprehensive and updated overview of the supply in specific locations.

## Specific use cases
- Real estate market analysis to determine average prices in an area.
- Competition monitoring for hosts and property managers.
- Historical data collection for price prediction models.
- Identification of profitable property investment opportunities.

## When to use it
You should use this toolset when you need to extract massive data from property listings, price comparisons, availability, and features from the supported platforms into a structured format like CSV or Pandas DataFrames, instead of manually navigating the sites.

## Technologies used
The project is developed in Python and uses the following main libraries:
- Selenium: For browser automation and interaction with dynamic pages loaded with JavaScript.
- BeautifulSoup (bs4): For efficient parsing and data extraction from HTML code.
- Pandas: For structuring, cleaning, and storing the extracted information.
- Webdriver Manager: For automatic management of browser drivers.
- Tqdm: To display progress bars during massive data extraction.

## How to use it
1. Clone this repository to your local environment.
2. Ensure you have Python installed along with the Google Chrome browser.
3. Install the required dependencies using the Python package installer (pip install selenium beautifulsoup4 pandas webdriver-manager tqdm).
4. Run the script corresponding to the platform you want to explore, for example, the Airbnb extraction file.
5. The scripts will launch an automated browser, navigate through the specified pages, and generate a file with the structured data upon completion.

## File structure
The repository includes multiple scripts adapted to different needs and platforms, such as specific versions for different geographic locations and functional tests for the extraction libraries.
