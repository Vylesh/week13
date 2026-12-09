import json as js
from datetime import datetime as dt
import hero as hr

try:
    with open("hero_save.json", "r") as f:
        player = js.load(f)
    print(f"Welcome back {player['name']}!")
except FileNotFoundError:
    name = input("New Hero Name: ")
    player = hr.new_hero(name)

gold , enemy = hr.adventure()
player['gold'] += gold
player['level'] = hr.level_for(player['gold'])
player['last_played'] = dt.now().strftime('%Y-%m-%d %H:%M')
print(f"You beat a {enemy} and earned {gold} gold.")

with open("hero_save.json", "w") as f:
    js.dump(player, f, indent=4)

print(f"{player['name']} | Level {player['level']} | Gold {player['gold']}")