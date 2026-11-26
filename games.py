import json

games = [
    {"title": "Portal", "year": 2007, "completed": True},
    {"title": "Hades", "year": 2020, "completed": False},
    {"title": "Celeste", "year": 2018, "completed": True},
]

with open("games.json", "w", encoding="utf-8") as file:
    json.dump(
        games,
        file,
        ensure_ascii=False,
        indent=2,
    )

with open("games.json", "r", encoding="utf-8") as file:
    loaded_games = json.load(file)

for game in loaded_games:
    if game["completed"]:
        print(game["title"])