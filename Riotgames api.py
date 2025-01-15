import requests
import pandas as pd
import matplotlib.pyplot as plt

# Riot API
API_KEY = "your_api_key_here"
REGION = "tr1"
MATCH_REGION = "europe"

# Summoner info
def get_summoner_data(summoner_name):
    url = f"https://{REGION}.api.riotgames.com/lol/summoner/v4/summoners/by-name/{summoner_name}"
    headers = {"X-Riot-Token": API_KEY}
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Hata: {response.status_code}")
        return None

# PUUID
def get_match_ids(puuid, count=5):
    url = f"https://{MATCH_REGION}.api.riotgames.com/lol/match/v5/matches/by-puuid/{puuid}/ids?start=0&count={count}"
    headers = {"X-Riot-Token": API_KEY}
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Hata: {response.status_code}")
        return None

#  Match id
def get_match_details(match_id):
    url = f"https://{MATCH_REGION}.api.riotgames.com/lol/match/v5/matches/{match_id}"
    headers = {"X-Riot-Token": API_KEY}
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Hata: {response.status_code}")
        return None

# Visualization
def visualize_match_data(match_details):
    participants = match_details['info']['participants']

    # STATISTICS
    data = []
    for player in participants:
        data.append({
            "Summoner": player["summonerName"],
            "Kills": player["kills"],
            "Deaths": player["deaths"],
            "Assists": player["assists"]
        })

    # Pandas DataFrame
    df = pd.DataFrame(data)
    print(df)

    # Bar
    df.plot(x="Summoner", y=["Kills", "Deaths", "Assists"], kind="bar", figsize=(10, 6))
    plt.title("END game stats")
    plt.xlabel("Players")
    plt.ylabel("Stats")
    plt.show()

# Main
if __name__ == "__main__":
    summoner_name = input("Enter your name: ")


    summoner_data = get_summoner_data(summoner_name)
    if summoner_data:
        print("Player info:", summoner_data)


        puuid = summoner_data["puuid"]
        match_ids = get_match_ids(puuid, count=5)
        if match_ids:
            print("Last match ids", match_ids)


            match_details = get_match_details(match_ids[0])
            if match_details:
                print("First Match Details Received")
                visualize_match_data(match_details)
            else:
                print("First Match Details couldn't Received")
        else:
            print("Match details received")
    else:
        print("Match details couldn't received.")
