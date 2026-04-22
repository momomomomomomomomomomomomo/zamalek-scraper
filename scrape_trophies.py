import requests
from bs4 import BeautifulSoup
import json
import logging
import re

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

URL = "https://en.wikipedia.org/wiki/Zamalek_SC"

def clean_text(text):
    # Remove references like [158]
    text = re.sub(r'\[\d+\]', '', text)
    # Replace newlines with spaces and strip
    return text.replace('\n', ' ').strip()

def scrape_trophies():
    logger.info(f"Fetching data from {URL}")
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
    response = requests.get(URL, headers=headers)
    response.raise_for_status()

    soup = BeautifulSoup(response.content, 'html.parser')
    
    # Find the Honours section
    heading = soup.find(id='Honours')
    if not heading:
        logger.error("Could not find 'Honours' section.")
        return []

    # The table is the next table element after the heading's parent div
    honours_table = heading.parent.find_next_sibling('table')
    if not honours_table:
        logger.error("Could not find honours table.")
        return []

    trophies = []
    current_type = ""
    
    for row in honours_table.find_all('tr')[1:]: # skip header
        cells = row.find_all(['td', 'th'])
        if not cells:
            continue
            
        # The first column might be 'Type' if it has rowspan
        if 'rowspan' in cells[0].attrs:
            current_type = clean_text(cells[0].get_text())
            cells = cells[1:]
        elif len(cells) == 1 and cells[0].name == 'th':
            # Maybe a subheader
            current_type = clean_text(cells[0].get_text())
            continue

        if len(cells) >= 3:
            competition = clean_text(cells[0].get_text())
            titles_str = clean_text(cells[1].get_text())
            seasons = clean_text(cells[2].get_text())
            
            # Extract number of titles (strip any trailing letters like 'S')
            titles_match = re.search(r'\d+', titles_str)
            titles = int(titles_match.group()) if titles_match else 0
            
            if competition and titles > 0:
                trophies.append({
                    "type": current_type,
                    "competition": competition,
                    "titles": titles,
                    "seasons": seasons
                })
                
    return trophies

if __name__ == "__main__":
    trophies_data = scrape_trophies()
    if trophies_data:
        with open("trophies.json", "w", encoding="utf-8") as f:
            json.dump({"trophies": trophies_data}, f, indent=4, ensure_ascii=False)
        logger.info(f"Successfully scraped {len(trophies_data)} competitions and saved to trophies.json")
    else:
        logger.warning("No trophies found.")
