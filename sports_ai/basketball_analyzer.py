import pandas as pd
import os

def analyze_basketball_matches():
    """
    Analyze basketball matches from data/basketball.csv.
    Calculate average total points and trends (high scoring or low scoring games).
    """
    data_path = os.path.join(os.path.dirname(__file__), 'data', 'basketball.csv')
    if not os.path.exists(data_path):
        print("Basketball data not found. Please ensure data/basketball.csv exists.")
        return

    df = pd.read_csv(data_path)

    if df.empty:
        print("No basketball match data available.")
        return

    # Assume columns: date, home_team, away_team, home_points, away_points
    df['total_points'] = df['home_points'] + df['away_points']
    avg_total = df['total_points'].mean()

    # Define high scoring as > 200 points (adjustable)
    high_scoring_threshold = 200
    high_scoring_games = (df['total_points'] > high_scoring_threshold).sum()
    total_games = len(df)
    high_scoring_percentage = high_scoring_games / total_games if total_games > 0 else 0

    print(f"Average Total Points per Game: {avg_total:.2f}")
    print(f"High Scoring Games (> {high_scoring_threshold} points): {high_scoring_games}/{total_games} ({high_scoring_percentage:.2%})")

    # Trends: perhaps recent games
    if len(df) >= 10:
        recent_games = df.tail(10)
        recent_avg = recent_games['total_points'].mean()
        recent_high = (recent_games['total_points'] > high_scoring_threshold).sum() / 10
        print(f"Recent 10 Games Average: {recent_avg:.2f}, High Scoring: {recent_high:.2%}")

if __name__ == "__main__":
    analyze_basketball_matches()