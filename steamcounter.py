import os 

import requests

def get_steam_counts(game: str):
    search_url = f"https://store.steampowered.com/api/storesearch/?term={game}&l=english&cc=US"
    search_game = requests.get(search_url).json()
    if not search_game['items']:
        return "Game not found"
   

    app_id = search_game['items'][0]['id']
    game_name = search_game['items'][0]['name']

    id_url = f"https://api.steampowered.com/ISteamUserStats/GetNumberOfCurrentPlayers/v1/?appid={app_id}"
    player_counts = requests.get(id_url).json()

    if player_counts['response']['result'] == 1:
        players = player_counts['response']['player_count']
        return f"{game_name} (ID: {app_id}) has {players} active users"
    else:
        f"Found {game_name}, couldn't find player stats"

while True:
    game = input("Please enter game name here (type quit to quit):  ")
    if game.lower().strip() == "quit":
        print("Goodbye")
        break
    print(get_steam_counts(game))
    




