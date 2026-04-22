import requests
from bs4 import BeautifulSoup
import json
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

URL = "https://en.wikipedia.org/wiki/Zamalek_SC"

def scrape_players():
    logger.info(f"Fetching data from {URL}")
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
    response = requests.get(URL, headers=headers)
    response.raise_for_status()

    soup = BeautifulSoup(response.content, 'html.parser')
    
    # The players table is typically under a heading "Current squad"
    # Find the element with id="Current_squad"
    heading = soup.find(id='Current_squad')
    if not heading:
        logger.error("Could not find 'Current_squad' section.")
        return []

    # The table is likely the next table element after the heading
    squad_table = heading.parent.find_next_sibling('table')
    if not squad_table:
        logger.error("Could not find squad table.")
        return []

    players = []
    
    # We might have two tables or one table with two tbody. Let's parse all trs in the table
    for row in squad_table.find_all('tr'):
        cells = row.find_all(['td', 'th'])
        # A typical row has: No., Pos., Nation, Player
        if len(cells) >= 4 and not cells[0].name == 'th':
            try:
                # Extract number
                number = cells[0].get_text(strip=True)
                
                # Extract position (sometimes in title or text)
                pos = cells[1].get_text(strip=True)
                if not pos and cells[1].find('a'):
                    pos = cells[1].find('a').get('title', '')

                # Extract nationality (from img alt or text)
                nation = cells[2].get_text(strip=True)
                if not nation and cells[2].find('a'):
                    nation = cells[2].find('a').get('title', '')
                
                # Extract player name
                player_name = cells[3].get_text(strip=True)

                if number.isdigit() and player_name:
                    players.append({
                        "number": int(number),
                        "position": pos,
                        "nationality": nation,
                        "name": player_name
                    })
            except Exception as e:
                logger.warning(f"Error parsing row: {e}")
                
    return players

if __name__ == "__main__":
    players_data = scrape_players()
    if players_data:
        with open("players.json", "w", encoding="utf-8") as f:
            json.dump({"players": players_data}, f, indent=4, ensure_ascii=False)
        logger.info(f"Successfully scraped {len(players_data)} players and saved to players.json")
    else:
        logger.warning("No players found.")
