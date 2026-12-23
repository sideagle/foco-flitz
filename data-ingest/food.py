from dataclasses import dataclass

@dataclass(frozen=True)
class Food:
    raw_name: str
    station: str
    meal: str
    date: str
    nutrislice_id: str
    tags: tuple = ()