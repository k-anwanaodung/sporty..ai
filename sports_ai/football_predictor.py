import pandas as pd
import numpy as np
from scipy.stats import poisson
import os

def predict_football_scores():
    """
    Use Poisson distribution to calculate probabilities of football scores.
    Print a score probability table for each upcoming match.
    """
    data_path = os.path.join(os.path.dirname(__file__), 'data', 'matches.csv')
    if not os.path.exists(data_path):
        print("Match data not found. Please fetch data first using option 4.")
        return

    df = pd.read_csv(data_path)

    # Filter finished matches for calculating averages
    finished_matches = df[df['status'] == 'FINISHED']

    if finished_matches.empty:
        print("No historical match data available for predictions.")
        return

    # Calculate average goals per team
    team_stats = {}
    for _, match in finished_matches.iterrows():
        home_team = match['home_team']
        away_team = match['away_team']
        home_goals = match['home_score']
        away_goals = match['away_score']

        if home_team not in team_stats:
            team_stats[home_team] = {'home_goals': [], 'away_goals': []}
        if away_team not in team_stats:
            team_stats[away_team] = {'home_goals': [], 'away_goals': []}

        team_stats[home_team]['home_goals'].append(home_goals)
        team_stats[away_team]['away_goals'].append(away_goals)

    # Calculate averages
    for team in team_stats:
        team_stats[team]['avg_home'] = np.mean(team_stats[team]['home_goals']) if team_stats[team]['home_goals'] else 1.0
        team_stats[team]['avg_away'] = np.mean(team_stats[team]['away_goals']) if team_stats[team]['away_goals'] else 1.0

    # Find upcoming matches
    upcoming_matches = df[df['status'] != 'FINISHED']

    if upcoming_matches.empty:
        print("No upcoming matches found.")
        return

    for _, match in upcoming_matches.iterrows():
        home_team = match['home_team']
        away_team = match['away_team']

        # Get expected goals (simple average)
        lambda_home = team_stats.get(home_team, {'avg_home': 1.0})['avg_home']
        lambda_away = team_stats.get(away_team, {'avg_away': 1.0})['avg_away']

        print(f"\nPrediction for {home_team} vs {away_team}")
        print("Score | Probability")
        print("-" * 20)

        # Calculate probabilities for scores 0-4 for each
        for home_score in range(5):
            for away_score in range(5):
                prob = poisson.pmf(home_score, lambda_home) * poisson.pmf(away_score, lambda_away)
                print(f"{home_score}-{away_score}   | {prob:.4f}")

if __name__ == "__main__":
    predict_football_scores()