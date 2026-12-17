# LoL Match Stats Tracker

A small Python tool that looks up a League of Legends player by Riot ID, pulls their recent match history from the **Riot Games API** and charts kills / deaths / assists for everyone in the latest match.

## Stack
Python · requests · pandas · matplotlib

## Setup

```bash
pip install -r requirements.txt
```

Get a development key from the [Riot Developer Portal](https://developer.riotgames.com/) and expose it as an environment variable (keys are never committed):

```powershell
$env:RIOT_API_KEY = "RGAPI-..."      # PowerShell
```
```bash
export RIOT_API_KEY="RGAPI-..."      # bash
```

## Usage

```bash
python riot_stats.py
Riot ID (GameName#TAG): Faker#KR1
```

## How it works
1. `account-v1` – resolves the Riot ID to a PUUID
2. `match-v5` – fetches the 5 most recent match IDs and the latest match's details
3. pandas builds a table of per-player stats, matplotlib draws a grouped bar chart

Requests use the `europe` regional route; change `REGIONAL_HOST` in `riot_stats.py` for other regions.
