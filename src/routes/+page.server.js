import { supabase } from "#lib/supabaseClient.js";

export async function load() {
  const [{ data: shelves }, { data: rows }] = await Promise.all([
    supabase
      .from("shelves")
      .select("slug, display_name")
      .eq("active", true)
      .order("sort_order"),
    supabase
      .from("shelf_food_list")
      .select(
        "shelf_slug, slug, name, pinned, weeks_seen, last_seen, next_seen",
      )
      .order("pinned", { ascending: false })
      .order("next_seen", { ascending: true, nullsFirst: false })
      .limit(1000),
  ]);

  const foodsByShelf = Object.groupBy(rows ?? [], (r) => r.shelf_slug);
  return { shelves: shelves ?? [], foodsByShelf };
}
