
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "sample_matches.csv"


def load_matches():
    return pd.read_csv(DATA_FILE)


def analyze_teams(matches):
    teams = {}

    for _, match in matches.iterrows():
        home = match["home_team"]
        away = match["away_team"]
        hg = int(match["home_goals"])
        ag = int(match["away_goals"])

        for team in (home, away):
            if team not in teams:
                teams[team] = {
                    "played": 0,
                    "goals_for": 0,
                    "goals_against": 0,
                    "points": 0
                }

        teams[home]["played"] += 1
        teams[away]["played"] += 1

        teams[home]["goals_for"] += hg
        teams[home]["goals_against"] += ag
        teams[away]["goals_for"] += ag
        teams[away]["goals_against"] += hg

        if hg > ag:
            teams[home]["points"] += 3
        elif ag > hg:
            teams[away]["points"] += 3
        else:
            teams[home]["points"] += 1
            teams[away]["points"] += 1

    return sorted(
        teams.items(),
        key=lambda item: item[1]["points"],
        reverse=True
    )


if __name__ == "__main__":
    matches = load_matches()
    results = analyze_teams(matches)

    for team, stats in results:
        print(team, stats)
