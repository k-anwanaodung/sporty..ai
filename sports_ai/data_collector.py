import requests
import pandas as pd
import os

# Football-Data.org API configuration
API_KEY = "your_api_key_here"  # Replace with your actual API key from football-data.org
BASE_URL = "https://api.football-data.org/v4"
HEADERS = {"X-Auth-Token": API_KEY}

# Competition ID for Premier League (PL)
COMPETITION_ID = "PL"

def fetch_match_data():
    """
    Fetch live football match data from football-data.org API.
    Handles upcoming matches by setting scores to 0.
    Saves data to data/matches.csv.
    """
    try:
        # Fetch matches for the current season
        url = f"{BASE_URL}/competitions/{COMPETITION_ID}/matches"
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()
        data = response.json()

        matches = []
        for match in data['matches']:
            home_team = match['homeTeam']['name']
            away_team = match['awayTeam']['name']
            date = match['utcDate'][:10]  # YYYY-MM-DD
            status = match['status']

            if status == 'FINISHED':
                home_score = match['score']['fullTime']['home']
                away_score = match['score']['fullTime']['away']
            else:
                # Upcoming or live matches, set scores to 0
                home_score = 0
                away_score = 0

            matches.append({
                'date': date,
                'home_team': home_team,
                'away_team': away_team,
                'home_score': home_score,
                'away_score': away_score,
                'status': status
            })

        # Create DataFrame and save to CSV
        df = pd.DataFrame(matches)
        data_dir = os.path.join(os.path.dirname(__file__), 'data')
        os.makedirs(data_dir, exist_ok=True)
        csv_path = os.path.join(data_dir, 'matches.csv')
        df.to_csv(csv_path, index=False)
        print(f"Match data fetched and saved to {csv_path}")

    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        print("Make sure your API key is valid and you have internet connection.")
    except KeyError as e:
        print(f"Error parsing API response: {e}")

if __name__ == "__main__":
    fetch_match_data()