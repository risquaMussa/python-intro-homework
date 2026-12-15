
import os
import requests
import matplotlib.pyplot as plt
from dotenv import load_dotenv



try:
    with open(".env", encoding="utf-8") as env_file:
        for line in env_file:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            value = value.strip().strip("\"'")
            os.environ.setdefault(key.strip(), value)
except FileNotFoundError:
    pass

load_dotenv()
API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("API key not found!")
    exit()

URL = "https://api.restcountries.com/countries/v5"

headers = {"Authorization": f"Bearer {API_KEY}"}

def fetch_data(search_name):
    """Fetch country data from the REST Countries API."""

   #params: Information we want.
    params = {
        "q": search_name,
        "limit": 100,
        "response_fields": "names.common,capitals,region,population,area"
    }

    try:   # send GET request to the API
        response = requests.get(
            URL,
            headers=headers,
            params=params,
            timeout=15
        )

        response.raise_for_status()    # raise an exception for HTTP errors
   
    except requests.exceptions.RequestException as error:
        print(f"Error fetching country data: {error}")
        return []  # return an empty list if there was an error fetching data

    data = response.json()

    records = data.get("data", {}).get("objects", [])

    return records 

# Fetch countries by region from the REST Countries API
def fetch_region_data(region):
    """Fetch countries belonging to a selected region."""

    params = {
   
        "limit": 100,
        "response_fields": "names.common,capitals,region,population,area"
    }

    try:
        response = requests.get(
            URL,
            headers=headers,
            params=params,
            timeout=15
        )

        response.raise_for_status()

    except requests.exceptions.RequestException as error:
        print(f"Error fetching region data: {error}")
        return []

    data = response.json()
    records = data.get("data", {}).get("objects", [])

    region_countries = [
        country for country in records
        if country.get("region", "").lower() == region.lower()
    ]

    return region_countries

def process_data(records):
    """Process and display country data."""
    if not records:
        print("No country data available.")
        return  
    
    countries = []  # List to store processed country information
    for country in records:
        name = country.get("names", {}).get("common", "N/A")
        
        capitals = country.get("capitals", [])   
        
        #isinstance check to ensure the first capital is a dictionary before accessing its "name" key
        capital = (
            capitals[0].get("name", "N/A")
            if capitals and isinstance(capitals[0], dict)
            else "N/A"
        )
        
        region = country.get("region", "N/A")
        population = country.get("population", "N/A")
        area = country.get("area", {}).get("kilometers", "N/A")

        # Create a dictionary to store the processed country information
        country_info = { 
            "name": name,
            "capital": capital,
            "region": region,
            "population": population,
            "area": area
        }

        countries.append(country_info)  # Add the processed country information to the list

    return countries

# records = fetch_data()
# countries = process_data(records)


def display_results(results):
    """Display country information in a readable format."""

    for country in results:
        print("-" * 40)
        print(f"Name: {country['name']}")
        print(f"Capital: {country['capital']}")
        print(f"Region: {country['region']}")
        print(f"Population: {country['population']}")
        print(f"Area: {country['area']} km²")

    print("-" * 40)

##============week 11 assignment: Population Chart ============
def create_population_chart(countries, region):
    """Create and save a population chart for a selected region."""
    if not countries:
        print(f"No countries found for region: {region}")
        return
   
    # Sort countries by population in descending order
    countries = sorted(
    countries,
    key=lambda country: country["population"],
    reverse=True
)

    names = [country["name"] for country in countries]

   # Convert population to millions to makes the chart easier to read.
    populations = [
        country["population"] / 1_000_000
        for country in countries
    ]

    plt.figure(figsize=(12, 6))

    plt.bar(names, populations)

    plt.title(f"Population of Countries in region {region}")
    plt.xlabel("Country")
    plt.ylabel("Population (millions)")

    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    plt.savefig("country_population.png")
    plt.show() 

#==================chart end==================

# Function to search for a country by name
def search_country(countries, search_name):
    """Find a country by its name."""   # Returns the country dictionary if found, otherwise None
    for country in countries:
        if country["name"].lower() == search_name.lower():
            return country
    return None

#main function to run the program
def main():
    search_name = input("Enter a country name: ") 
    
    records = fetch_data(search_name)
    countries = process_data(records)

    if not countries:
        print("Country not found.")
        return []

   
    result = search_country(countries, search_name)
    
    if result:
        print("Country found:")
        display_results([result])
    else:
        print("Country not found.")

    region = input("Enter a region to view its population chart: ")
    region_records = fetch_region_data(region)
    region_countries = process_data(region_records)

    create_population_chart(region_countries, region)

if __name__ == "__main__":
    
    
    main()