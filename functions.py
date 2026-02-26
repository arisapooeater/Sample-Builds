import requests # Must import requests so we can use API
import matplotlib
import time
import os

# API Base URL for all world-wide countries
API_URL = "https://www.apicountries.com/countries"

# Dictionary to store collected Pokémon
mycountrylist = {}

def search_country(name):
    """Search for a country by name and return its details.""" # Triple quotes is a docstring - allows multiline comments!
    response = requests.get(f"{API_URL}{name.lower()}")
    if response.status_code == 200:
        data = response.json()
        return {
            "name": data["name"].capitalize(),
            "capital": data["capital"],
            "region": data["region"],
            "population": data["population"],
            "languages": data["languages"],
            "currencies": data["currencies"],
            "flags": data["flags"],
        }
    
    else:
        print("Country not found.")
        return 
    
def add_country(name):
    """Add a country to My Country List."""
    country = search_country(name)
    if country:
        mycountrylist[country["name"]] = country
        print(f"{country['name']} added to Pokédex.")

def view_mycountrylist():
    """Display all collected countries."""
    if mycountrylist:
        for name, details in mycountrylist.items():
            print(f"{name} - capital: {details['capital']}, Region: {details['region']}, Population: {details['population']}, Languages: {details['languages']}, Flags: {details['flags']}")
    else:
        print("Your My Country List is empty.")

def remove_country(name):
    """Remove a country from My Country List."""
    if name.capitalize() in mycountrylist:
        del mycountrylist[name.capitalize()]
        print(f"{name.capitalize()} removed from My Country List.")
    else:
        print("Country not found in your My Country List.")

#<------------------------------TEST YOUR FUNCTIONS BELOW------------------------------>

