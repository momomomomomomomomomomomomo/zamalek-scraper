# Zamalek SC Scraper

This project contains Python web scrapers built with BeautifulSoup to extract and format data about the Egyptian football club **Zamalek SC**. 

The scrapers extract the latest data from Wikipedia and format it into structured, easy-to-use JSON files.

## Features

This repository includes three dedicated scrapers:

1. **Players Scraper (`scrape_players.py`)**
   - Scrapes the "Current squad" section.
   - Extracts player numbers, positions, nationalities, and names.
   - Output: `players.json`

2. **Trophies Scraper (`scrape_trophies.py`)**
   - Scrapes the "Honours" section, covering domestic and continental achievements.
   - Extracts competition types, names, total titles, and winning seasons.
   - Output: `trophies.json`

3. **Positions Scraper (`scrape_positions.py`)**
   - Scrapes the current season's league table for the Egyptian Premier League.
   - Extracts team standings, points, goals for/against, and matches played.
   - Output: `positions.json`

## Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/momomomomomomomomomomomomo/zamalek-scraper.git
   cd zamalek-scraper
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Each scraper has a dedicated script that can be executed independently. 

To scrape **Players**:
```bash
python scrape_players.py
```

To scrape **Trophies (Honours)**:
```bash
python scrape_trophies.py
```

To scrape **Positions (League Table)**:
```bash
python scrape_positions.py
```

Once a script completes successfully, a `.json` file containing the scraped data will be generated in the root directory.

## Requirements

- `python 3.x`
- `requests`
- `beautifulsoup4`
