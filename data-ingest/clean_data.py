import re
import unicodedata

CODE_RULES = [  # case-sensitive: these codes are always uppercase in the data
    (r"^(?:A9|SF|CAT)\s+", ""),         # leading: "A9 Meatball...", "SF Chicken Tandoori", "CAT Macaroni..."
    (r"\s+(?:A9|HD|RTB)\s*$", ""),      # trailing: "Steamed Corn A9", "Blueberry Pie  HD"
    (r"(?:\s+-)?\s+SF\s*$", ""),        # "Garlic Butter SF", "Scampi Toppings - SF"
    (r"(?:\s+H&S)?\s+KWC\s*$", ""),     # "Soup ... H&S KWC", "Pasta Rice Noodle KWC"
    (r"\s+Grill\s*$", ""),   # "Bolognese Sauce  Grill", "Alfredo Sauce Grill"
]

NOISE_RULES = [  # case-insensitive
    (r"^Bakery\s+", ""),                                    # "Bakery Danish..." -> "Danish..."
    (r"\s*\((?:K|FF|Inst)\)\s*$", ""),                      # trailing (K), (FF), (Inst)
    (r'\s+(?:(?:FTO|TFF)\s+)?\d+(?:\.\d+)?\s*(?:"|(?:oz|slc|slices)\b).*$', ""),  # sizes: 10", 1.6oz, 15 Slices Loaf
]

TYPO_FIXES = {"quesdilla": "quesadilla", "brussel": "brussels"}

def _match_case(match, right):
    return right.capitalize() if match.group(0)[0].isupper() else right

def clean_tag(t: str) -> str:
    return t.strip().lower().replace(" ", "-")   # "Gluten Free" -> "gluten-free", "Local Regional" -> "local-regional"

def clean_name(raw: str) -> str:
    s = raw.strip().replace("’", "'")
    for pattern, replacement in CODE_RULES:
        s = re.sub(pattern, replacement, s)
    for pattern, replacement in NOISE_RULES:
        s = re.sub(pattern, replacement, s, flags=re.I)
    s = re.sub(r"\s*&\s*", " and ", s)          # "Peas & Carrots" -> "Peas and Carrots"
    for wrong, right in TYPO_FIXES.items():
        s = re.sub(rf"\b{wrong}\b", lambda m, r=right: _match_case(m, r), s, flags=re.I)
    return re.sub(r"\s+", " ", s).strip()

def make_slug(name: str) -> str:
    """Key: lowercase ASCII, no apostrophes, words joined by hyphens."""
    s = unicodedata.normalize("NFKD", name)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.lower().replace("&", " and ").replace("-", " ").replace("'", "")
    s = re.sub(r"[^a-z0-9\s]", "", s)
    return re.sub(r"\s+", "-", s.strip())

def resolve_slug(raw_name: str, aliases: dict[str, str]) -> str:
    slug = make_slug(clean_name(raw_name))
    return aliases.get(slug, slug)