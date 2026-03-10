import os
import sys

# Add the current directory to the path so we can import modules
sys.path.append(os.path.dirname(__file__))

from football_predictor import predict_football_scores
from virtual_analyzer import analyze_football_trends
from basketball_analyzer import analyze_basketball_matches
from data_collector import fetch_match_data
from charts import plot_football_goals, plot_basketball_points

def main():
    while True:
        print("\nSports AI - Main Menu")
        print("1. Football Prediction")
        print("2. Virtual Football Analysis")
        print("3. Basketball Analysis")
        print("4. Fetch Latest Match Data")
        print("5. Football Goal Chart")
        print("6. Basketball Points Chart")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ").strip()

        if choice == '1':
            predict_football_scores()
        elif choice == '2':
            analyze_football_trends()
        elif choice == '3':
            analyze_basketball_matches()
        elif choice == '4':
            fetch_match_data()
        elif choice == '5':
            plot_football_goals()
        elif choice == '6':
            plot_basketball_points()
        elif choice == '7':
            print("Exiting Sports AI. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()