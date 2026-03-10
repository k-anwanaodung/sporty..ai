# Sports AI

A professional Python project for analyzing football and basketball matches and predicting upcoming games using historical data and live match stats.

## Features

- **Football Prediction**: Uses Poisson distribution to predict match scores.
- **Virtual Football Analysis**: Analyzes trends like Over 2.5 goals probability.
- **Basketball Analysis**: Calculates average points and scoring trends.
- **Data Collection**: Fetches live football data from football-data.org API.
- **Charts**: Visualizes trends in goals and points using matplotlib.

## Installation

1. Install Python dependencies:
   ```
   pip install -r requirements.txt
   ```

2. For data collection, get an API key from [football-data.org](https://www.football-data.org/) and replace `your_api_key_here` in `data_collector.py`.

## Usage

Run the main program:
```
python main.py
```

Select options from the menu to perform different analyses.

## Project Structure

```
sports_ai/
├── main.py                 # Menu-driven main program
├── football_predictor.py   # Football score predictions
├── virtual_analyzer.py     # Football trend analysis
├── basketball_analyzer.py  # Basketball match analysis
├── charts.py               # Data visualization
├── data_collector.py       # Fetch live match data
├── requirements.txt        # Python dependencies
└── data/
    ├── matches.csv         # Football match data
    └── basketball.csv      # Basketball match data
```