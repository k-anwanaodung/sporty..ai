import pandas as pd
import matplotlib.pyplot as plt
import os

def plot_football_goals():
    """
    Plot football total goals trend.
    """
    data_path = os.path.join(os.path.dirname(__file__), 'data', 'matches.csv')
    if not os.path.exists(data_path):
        print("Match data not found. Please fetch data first using option 4.")
        return

    df = pd.read_csv(data_path)
    finished_matches = df[df['status'] == 'FINISHED'].copy()
    finished_matches['total_goals'] = finished_matches['home_score'] + finished_matches['away_score']
    finished_matches['date'] = pd.to_datetime(finished_matches['date'])
    finished_matches = finished_matches.sort_values('date')

    plt.figure(figsize=(10, 6))
    plt.plot(finished_matches['date'], finished_matches['total_goals'], marker='o')
    plt.title('Football Total Goals Trend')
    plt.xlabel('Date')
    plt.ylabel('Total Goals')
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.tight_layout()
    plt.show()

def plot_basketball_points():
    """
    Plot basketball total points trend.
    """
    data_path = os.path.join(os.path.dirname(__file__), 'data', 'basketball.csv')
    if not os.path.exists(data_path):
        print("Basketball data not found. Please ensure data/basketball.csv exists.")
        return

    df = pd.read_csv(data_path)
    df['total_points'] = df['home_points'] + df['away_points']
    df['date'] = pd.to_datetime(df['date'])
    df = df.sort_values('date')

    plt.figure(figsize=(10, 6))
    plt.plot(df['date'], df['total_points'], marker='o', color='orange')
    plt.title('Basketball Total Points Trend')
    plt.xlabel('Date')
    plt.ylabel('Total Points')
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    # For testing, can call one
    plot_football_goals()