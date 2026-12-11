
import os
import requests

API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("API key not found!")
    exit()

URL = "https://api.restcountries.com/countries/v5"

headers = {"Authorization": f"Bearer {API_KEY}"}

def fetch_data():
    """Fetch country data from the REST Countries API."""

   #params: Information we want.
    params = {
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

#display all countries
#display_results(countries)

# Function to search for a country by name
def search_country(countries, search_name):
    """Find a country by its name."""   # Returns the country dictionary if found, otherwise None
    for country in countries:
        if country["name"].lower() == search_name.lower():
            return country
    return None

#main function to run the program
def main():
    records = fetch_data()
    countries = process_data(records)

    search_name = input("Enter a country name: ")
    result = search_country(countries, search_name)
    
    if result:
        print("Country found:")
        display_results([result])
    else:
        print("Country not found.")

if __name__ == "__main__":
    main()

   