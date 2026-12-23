import requests
import time

BASE = 'https://api.nutrislice.com/menus/dartmouthcollege/menu/api/weeks/school/1953-commons/menu-type/'
MEALS = ['breakfast', 'lunch', 'dinner']
HEADERS = {"User-Agent": "Mozilla/5.0"}


def fetch_menu(date: str):
    collection = []
    for period in MEALS:
        response = requests.get(BASE + period + '/' + date, headers=HEADERS, timeout=10)
        if response.status_code == 200:
            print(period, date, 'success!')
            data = response.json()
            collection.append(data)
        else:
            print(response.status_code)
            raise SystemExit(1)
        time.sleep(0.5)
    return collection