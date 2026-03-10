import pandas as pd
import os

def analyze_football_trends():
    """
    Analyze football match trends from data/matches.csv.
    Calculate Over 2.5 goals probability and streak of last 5 matches.
    """
    data_path = os.path.join(os.path.dirname(__file__), 'data', 'matches.csv')
    if not os.path.exists(data_path):
        print("Match data not found. Please fetch data first using option 4.")
        return

    df = pd.read_csv(data_path)
    finished_matches = df[df['status'] == 'FINISHED']

    if finished_matches.empty:
        print("No historical match data available for analysis.")
        return

    # Calculate total goals
    finished_matches['total_goals'] = finished_matches['home_score'] + finished_matches['away_score']
    over_25 = (finished_matches['total_goals'] > 2.5).sum()
    total_matches = len(finished_matches)
    over_25_prob = over_25 / total_matches if total_matches > 0 else 0

    print(f"Overall Over 2.5 Goals Probability: {over_25_prob:.2%} ({over_25}/{total_matches})")

    # Analyze per team
    teams = set(finished_matches['home_team']).union(set(finished_matches['away_team']))

    print("\nTeam Analysis:")
    for team in sorted(teams):
        team_matches = finished_matches[(finished_matches['home_team'] == team) | (finished_matches['away_team'] == team)]
        if len(team_matches) < 5:
            continue

        # Last 5 matches
        last_5 = team_matches.tail(5)
        last_5_over = (last_5['total_goals'] > 2.5).sum()

        # Overall for team
        team_over = (team_matches['total_goals'] > 2.5).sum()
        team_prob = team_over / len(team_matches)

        print(f"{team}: Over 2.5 in last 5: {last_5_over}/5, Overall prob: {team_prob:.2%}")

if __name__ == "__main__":
    analyze_football_trends()