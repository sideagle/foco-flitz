import os
from pathlib import Path
from dotenv import load_dotenv
from supabase import create_client, Client

ROOT_DIR = Path(__file__).resolve().parent.parent
load_dotenv(ROOT_DIR / ".env.local")

def get_supabase() -> Client:
    url = os.environ.get("PUBLIC_SUPABASE_URL")
    key = os.environ.get("SUPABASE_SECRET_KEY")
    if not url or not key:
        raise RuntimeError("Missing SUPABASE_URL or SUPABASE_SECRET_KEY in environment")
    return create_client(url, key)

def load_aliases(supabase: Client) -> dict[str, str]:
    resp = supabase.table("food_aliases").select("alias_slug, canonical_slug").limit(5000).execute()
    aliases = {r["alias_slug"]: r["canonical_slug"] for r in resp.data}
    # no chains: an alias must point straight at a final slug
    chains = {a: c for a, c in aliases.items() if c in aliases}
    if chains:
        raise RuntimeError(f"alias chains found, fix these first: {chains}")
    print(f"loaded {len(aliases)} aliases")
    return aliases

def batch_upsert(
    supabase: Client,
    table: str,
    rows: list[dict],
    conflict: str,
    size: int = 500,
    **kwargs,
) -> None:
    for i in range(0, len(rows), size):
        batch = rows[i : i + size]
        supabase.table(table).upsert(batch, on_conflict=conflict, **kwargs).execute()

def delete_stale(supabase, fetched_keys, start, end):
    # read sightings between start and end date
    existing, page = [], 0
    while True:
        batch = (supabase.table("sightings")
                 .select("id,food_slug,date,station,meal")
                 .gte("date", start).lte("date", end)
                 .order("id").range(page * 1000, page * 1000 + 999)
                 .execute().data)
        existing += batch
        if len(batch) < 1000:
            break
        page += 1

    # find sightings from database not in fetched_keys
    stale = [r["id"] for r in existing
             if (r["food_slug"], r["date"], r["station"], r["meal"]) not in fetched_keys]

    # refuse to delete if more than 25% or 50 rows are identified as stale
    if len(stale) > max(50, 0.25 * len(existing)):
        raise RuntimeError(f"refusing to delete {len(stale)} of {len(existing)} rows")

    # delete stale from supabase
    for i in range(0, len(stale), 200):
        supabase.table("sightings").delete().in_("id", stale[i:i + 200]).execute()
    print(f"deleted {len(stale)} stale sightings")