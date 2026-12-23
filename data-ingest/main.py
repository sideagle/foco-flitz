from db import get_supabase, load_aliases, batch_upsert, delete_stale
from fetch_nutrislice import fetch_menu
from parse_menu import parse_menu
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from transform import build_slug_lookup, build_sightings

IGNORE_STATIONS = ['Farmstand', 'Farmstand North', 'Deli'] # these stations have toppings and sauces, nothing worth tracking
EXPECTED_MEALS = {"Breakfast", "Lunch", "Dinner"}


# prevent script from running if file is imported as a module
def main():
    # establish db connection and pull aliases
    supabase = get_supabase()
    aliases = load_aliases(supabase)

    # fetch week's menu, load as Food objects
    today = datetime.now(ZoneInfo('America/New_York')).date()
    sunday = today - timedelta(days=(today.weekday() + 1) % 7)
    last_day = sunday + timedelta(days=6)
    menu = fetch_menu(sunday.strftime("%Y/%m/%d"))

    foods = []
    for chunk in menu:
        foods.extend(parse_menu(chunk, ignore_stations=IGNORE_STATIONS))

    # exit in the event of a bad fetch
    if not foods:
        print("No menu items found for this week.")
        raise SystemExit(1)

    meals_found = {f.meal for f in foods}
    if not meals_found >= EXPECTED_MEALS:
        raise RuntimeError(f"incomplete fetch, meals found: {meals_found}")

    # build slug lookup and sightings lookup
    slug_lookup = build_slug_lookup(foods, aliases)
    sightings = build_sightings(foods, aliases)

    # convert lookups to tables
    food_rows = [{"slug": s, "name": n} for s, n in slug_lookup.items()]
    sighting_rows = [{**r, "dietary_tags": sorted(r["dietary_tags"])} for r in sightings.values()] # convert dietary tags from set to list

    # send to database
    batch_upsert(supabase, "foods", food_rows, "slug", ignore_duplicates=True)
    batch_upsert(supabase, "sightings", sighting_rows, "food_slug,date,station,meal")

    # delete any stale data
    fetched_keys = set(sightings)    # sightings is the dict from build_sightings
    delete_stale(supabase, fetched_keys,
                start=today.isoformat(),
                end=last_day.isoformat())

if __name__ == "__main__":
    main()
