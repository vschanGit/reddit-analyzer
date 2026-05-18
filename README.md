# reddit-analyzer

A personal, non-commercial tool for analyzing public subreddit data to identify posting patterns, engagement trends, and content performance. Built as a learning project to explore Reddit's public API, data analysis with Python, and dashboard visualization.

## What it does

- Fetches public post data from specified subreddits via the Reddit API (read-only)
- Analyzes posting time vs. engagement, post types, flair performance, and title characteristics
- Visualizes results in an interactive Streamlit dashboard

## What it does NOT do

- No writing, commenting, voting, or any interaction with Reddit
- No storing of personal user data
- No commercial use
- No automated posting or bot behavior

## Project structure

reddit-analyzer/

├── src/

│   ├── collector/        # Reddit API data fetching via PRAW

│   ├── analyzer/         # Data processing and analysis (Pandas)

│   └── dashboard/        # Streamlit dashboard

├── data/

│   ├── raw/              # Raw API responses (gitignored)

│   └── processed/        # Cleaned datasets (gitignored)

├── tests/

├── docs/

├── .env.example

├── requirements.txt

└── README.md

## Setup

```bash
git clone https://github.com/vschanGit/reddit-analyzer.git
cd reddit-analyzer
pip install -r requirements.txt
cp .env.example .env
```

## Tech stack

- Python 3.11+
- PRAW (Reddit API wrapper)
- Pandas
- Plotly
- Streamlit

## Status

Work in progress. Currently building the data collection layer.