"""League of Legends match stats tracker using the Riot Games API.

Looks up a player by Riot ID (GameName#TAG), fetches their most recent
matches and charts kills/deaths/assists for every player in the latest one.
"""
import os
import sys

import matplotlib.pyplot as plt
import pandas as pd
import requests

API_KEY = os.environ.get("RIOT_API_KEY")
REGIONAL_HOST = "https://europe.api.riotgames.com"
TIMEOUT = 10


def riot_get(path, params=None):
    response = requests.get(
        f"{REGIONAL_HOST}{path}",
        headers={"X-Riot-Token": API_KEY},
        params=params,
        timeout=TIMEOUT,
    )
    if response.status_code != 200:
        print(f"Request failed ({response.status_code}): {path}")
        return None
    return response.json()


def get_account(game_name, tag_line):
    return riot_get(f"/riot/account/v1/accounts/by-riot-id/{game_name}/{tag_line}")


def get_match_ids(puuid, count=5):
    return riot_get(f"/lol/match/v5/matches/by-puuid/{puuid}/ids", {"start": 0, "count": count})


def get_match_details(match_id):
    return riot_get(f"/lol/match/v5/matches/{match_id}")


def visualize_match_data(match_details):
    rows = [
        {
            "Player": p.get("riotIdGameName") or p.get("summonerName") or p["championName"],
            "Kills": p["kills"],
            "Deaths": p["deaths"],
            "Assists": p["assists"],
        }
        for p in match_details["info"]["participants"]
    ]
    df = pd.DataFrame(rows)
    print(df.to_string(index=False))

    df.plot(x="Player", y=["Kills", "Deaths", "Assists"], kind="bar", figsize=(10, 6))
    plt.title("End-of-game stats")
    plt.xlabel("Players")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.show()


def main():
    if not API_KEY:
        sys.exit("Set the RIOT_API_KEY environment variable first.")

    riot_id = input("Riot ID (GameName#TAG): ").strip()
    if "#" not in riot_id:
        sys.exit("Riot ID must look like GameName#TAG")
    game_name, tag_line = riot_id.split("#", 1)

    account = get_account(game_name, tag_line)
    if not account:
        sys.exit("Player not found.")

    match_ids = get_match_ids(account["puuid"])
    if not match_ids:
        sys.exit("No recent matches found.")
    print("Recent match IDs:", ", ".join(match_ids))

    details = get_match_details(match_ids[0])
    if not details:
        sys.exit("Could not load match details.")
    visualize_match_data(details)


if __name__ == "__main__":
    main()
