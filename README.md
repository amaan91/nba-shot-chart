# NBA Shot Chart Visualizer

An interactive web app for exploring NBA shot charts by player and season. Built with Python, Streamlit, and the NBA Stats API.

## Features

- Search any active NBA player
- Select season (2020-21 through 2024-25)
- Toggle between **Scatter** (made/missed) and **Hexbin** (volume by zone) chart types
- Metrics: FGA, FGM, FG%
- Local caching so repeated lookups are instant

## Demo

![screenshot](screenshot.png)

## Setup

```bash
git clone https://github.com/YOUR_USERNAME/nba-shot-chart.git
cd nba-shot-chart
pip install -r requirements.txt
streamlit run app.py
```

Then open `http://localhost:8501` in your browser.

## Tech Stack

| Tool | Purpose |
|---|---|
| `nba_api` | NBA Stats API wrapper |
| `pandas` | Data processing |
| `matplotlib` | Court drawing + shot plotting |
| `streamlit` | Web UI |

## Data

All data is sourced from the official [NBA Stats API](https://www.nba.com/stats) via the `nba_api` Python library. Shot data is cached locally in `.cache/` to avoid redundant API calls.
