import os
import requests

API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("API key not found!")
    exit()

URL = "https://api.restcountries.com/countries/v5"
headers = {"Authorization": f"Bearer {API_KEY}"}

def fetch_countries():
    all_countries = []
    offset = 0    # Starting point for pagination(STARTING OFFSET)
    more = True   # Flag to indicate if there are more countries to fetch

# Continue fetching countries as long as there are more to fetch
    while more:  
        params = {
            "response_fields": "names.common,capitals,region,population",
            "limit": 100,
            "offset": offset
        }

        try:
            response = requests.get(URL, headers=headers, params=params)

            if response.status_code != 200:
                print("Error: Could not retrieve countries.")
                print("Status code:", response.status_code)
                return None

            data = response.json()

            countries = data["data"]["objects"]
            all_countries.extend(countries)

            more = data["data"]["meta"]["more"]
            offset += 100

        except requests.exceptions.RequestException:
            print("Error: Could not connect to the server.")
            return None

    return all_countries

# Function to parse raw country data into a structured format
def parse_countries(country_data):
    countries = []

    for item in country_data:
        capitals = item.get("capitals") or []

        if capitals:
            capital = capitals[0].get("name", "N/A")
        else:
            capital = "N/A"

        country = {
            "name": item["names"]["common"],
            "capital": capital,
            "region": item.get("region", "N/A"),
            "population": item.get("population", 0)
        }

        countries.append(country)

    return countries

# Function to search countries by name
def search_by_name(countries):
    search_term = input("Search: ").lower()

    matches = []

    for country in countries:
        if search_term in country["name"].lower():
            matches.append(country)

    if matches:
        for country in matches:
            print(
                f'{country["name"]} — '
                f'Capital: {country["capital"]} | '
                f'Region: {country["region"]} | '
                f'Population: {country["population"]:,}'
            )
    else:
        print("No countries found.")

# Function to filter countries by region
def filter_by_region(countries):
    region_name = input("Enter region: ").lower()

    matches = []

    for country in countries:
        if country["region"].lower() == region_name:
            matches.append(country)

    matches.sort(key=lambda country: country["population"], reverse=True)

    if matches:
        for country in matches:
            print(
                f'{country["name"]} — '
                f'Capital: {country["capital"]} | '
                f'Population: {country["population"]:,}'
            )
    else:
        print("No countries found in that region.")

# Function to display the main menu
def display_menu():
    print("\n=== Country Explorer ===")
    print("1. Search by name")
    print("2. Filter by region")
    print("3. Quit")
    


# Main program loop Connect everything with the main program
def main():
    print("Loading countries...")

    country_data = fetch_countries()

    if country_data is None:
        return

    countries = parse_countries(country_data)

    print(f"Loaded {len(countries)} countries successfully!")

    while True:
        display_menu()

        choice = input("Choose an option (1-3): ")

        if choice == "1":
            search_by_name(countries)

        elif choice == "2":
            filter_by_region(countries)

        elif choice == "3":
            print("Thank you for using Country Explorer!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()