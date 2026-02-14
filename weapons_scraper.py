import requests
from bs4 import BeautifulSoup
import pandas as pd

BASE_URL = "https://helldivers.wiki.gg"
WEAPONS_URL = f"{BASE_URL}/wiki/Weapons"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; WeaponScraper/1.0)"
}

session = requests.Session()
session.headers.update(HEADERS)

def get_soup(url):
    response = session.get(url)
    response.raise_for_status()  # crash if bad request
    return BeautifulSoup(response.text, "html.parser")

def main():
    soup = get_soup(WEAPONS_URL)
    weapons = extract_weapon_links(soup)
    print(f"Found {len(weapons)} potential weapon links")

    # Ignore the first 50 count of links as they are not weapons
    counter = 1
    for w in weapons[49:]:
        print(f"{counter} {w}")
        counter += 1

def extract_weapon_links(soup):
    weapon_links = []

    # Find all links that go to /wiki/...
    for link in soup.find_all("a", href=True):
        href = link["href"]

        # TODO: Only keep actual weapon pages. This is not working atm.
        if href.startswith("/wiki/") and ":" not in href and "#" not in href:
            name = link.text.strip()

            if name:  # avoid empty links
                full_url = BASE_URL + href
                weapon_links.append({
                    "name": name,
                    "url": full_url
                })

    return weapon_links


if __name__ == "__main__":
    main()