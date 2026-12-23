from food import Food
from clean_data import clean_tag, clean_name, make_slug, resolve_slug
from collections import Counter, defaultdict

def build_slug_lookup(foods: list[Food], aliases: dict[str, str]) -> dict[str, str]:
    counts_by_slug: defaultdict[str, Counter[str]] = defaultdict(Counter) # each new key in dict will recieve counter
    for item in foods:
        slug = resolve_slug(item.raw_name, aliases)
        counts_by_slug[make_slug(slug)][clean_name(item.raw_name)] += 1

    # return dict of slug : most common name
    return {
        slug: counts.most_common(1)[0][0]
        for slug, counts in counts_by_slug.items()
    } 

def build_sightings(foods: list[Food], aliases: dict[str, str]):
    sightings = {}
    collisions = 0 # number of times the same item is attempted twice
    for food in foods:
        slug = resolve_slug(food.raw_name, aliases)
        key = (slug, food.date, food.station, food.meal)
        tags = {clean_tag(tag) for tag in food.tags}
        if key in sightings:
            collisions += 1
        else:
            sightings[key] = {
                'food_slug': slug,
                'raw_name': food.raw_name,
                'station': food.station,
                'meal': food.meal,
                'date': food.date,
                'nutrislice_id': food.nutrislice_id,
                'dietary_tags': tags
            }
    print(f"{len(sightings)} sightings, {collisions} collisions")
    return sightings
