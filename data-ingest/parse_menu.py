from __future__ import annotations
from food import Food

MEAL_BY_TYPE_ID = {42976: "Breakfast", 42977: "Lunch", 43228: "Dinner"}

def parse_menu(chunk: dict, ignore_stations: list[str] | None = None) -> list[Food]:
    IGNORE_STATIONS = ignore_stations or []
    items = []
    meal_id = chunk['menu_type_id']

    # loop through entries
    for day in chunk["days"]:
        current_station = ''
        for item in day["menu_items"]:
            food_data = item["food"]
            if food_data is None: # if no food data, must be station name
                current_station = item["text"]
            elif current_station not in IGNORE_STATIONS:
                tags = []
                for tag in food_data["icons"]["food_icons"]:
                    tags.append(tag["name"])
                items.append(Food(food_data['name'], current_station, MEAL_BY_TYPE_ID[meal_id], day["date"], str(food_data["id"]), tuple(tags)))
    return items