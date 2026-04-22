import requests
from bs4 import BeautifulSoup
import json
import logging
import re

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

URL = "https://en.wikipedia.org/wiki/2024%E2%80%9325_Egyptian_Premier_League"

def clean_text(text):
    # Remove references like [158]
    text = re.sub(r'\[.*?\]', '', text)
    return text.strip()

def scrape_positions():
    logger.info(f"Fetching data from {URL}")
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
    response = requests.get(URL, headers=headers)
    response.raise_for_status()

    soup = BeautifulSoup(response.content, 'html.parser')
    
    # Find all wikitables
    tables = soup.find_all('table', class_='wikitable')
    league_table = None
    
    for t in tables:
        first_th = t.find('th')
        if first_th and 'Pos' in first_th.get_text():
            league_table = t
            break

    if not league_table:
        logger.error("Could not find league table.")
        return []

    positions = []
    
    # Usually the headers are: Pos, Team, Pld, W, D, L, GF, GA, GD, Pts, Qualification
    # We will map standard headers to keys.
    headers_text = [clean_text(th.get_text()) for th in league_table.find_all('tr')[0].find_all(['th', 'td'])]
    
    for row in league_table.find_all('tr')[1:]:
        cells = row.find_all(['td', 'th'])
        if len(cells) < 10:
            continue
            
        pos = clean_text(cells[0].get_text())
        # The team name might be inside an 'a' tag
        team = clean_text(cells[1].get_text())
        pld = clean_text(cells[2].get_text())
        w = clean_text(cells[3].get_text())
        d = clean_text(cells[4].get_text())
        l = clean_text(cells[5].get_text())
        gf = clean_text(cells[6].get_text())
        ga = clean_text(cells[7].get_text())
        gd = clean_text(cells[8].get_text())
        pts = clean_text(cells[9].get_text())
        
        # Only add valid rows where Pos is a number
        if re.match(r'^\d+$', pos):
            positions.append({
                "position": int(pos),
                "team": team,
                "played": int(pld) if pld.isdigit() else 0,
                "won": int(w) if w.isdigit() else 0,
                "drawn": int(d) if d.isdigit() else 0,
                "lost": int(l) if l.isdigit() else 0,
                "goals_for": int(gf) if gf.isdigit() else 0,
                "goals_against": int(ga) if ga.isdigit() else 0,
                "goal_difference": gd,
                "points": int(pts) if pts.isdigit() else 0
            })
            
    return positions

if __name__ == "__main__":
    positions_data = scrape_positions()
    if positions_data:
        with open("positions.json", "w", encoding="utf-8") as f:
            json.dump({"positions": positions_data}, f, indent=4, ensure_ascii=False)
        logger.info(f"Successfully scraped {len(positions_data)} positions and saved to positions.json")
    else:
        logger.warning("No positions found.")
