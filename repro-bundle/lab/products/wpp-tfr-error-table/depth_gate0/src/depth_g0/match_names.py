"""Normalize and match UNSD / DHS country names to WPP names.

Matching uses only geographic names (no forecast errors). Aliases are frozen.
"""

from __future__ import annotations

import re
import unicodedata

# Frozen official-name aliases (source name → WPP name). Keys are normalized.
# Built from name-list comparison only, before any future-window error is computed.
_RAW_ALIASES: dict[str, str] = {
    "cape verde": "Cabo Verde",
    "libya arab jamahiriya": "Libya",
    "libyan arab jamahiriya": "Libya",
    "bolivia": "Bolivia (Plurinational State of)",
    "venezuela": "Venezuela (Bolivarian Republic of)",
    "iran, islamic republic of": "Iran (Islamic Republic of)",
    "iran islamic republic of": "Iran (Islamic Republic of)",
    "korea, democratic peoples republic of": "Dem. People's Republic of Korea",
    "korea democratic peoples republic of": "Dem. People's Republic of Korea",
    "democratic peoples republic of korea": "Dem. People's Republic of Korea",
    "korea, republic of": "Republic of Korea",
    "korea republic of": "Republic of Korea",
    "republic of korea": "Republic of Korea",
    "china - hong kong sar": "China, Hong Kong SAR",
    "china hong kong sar": "China, Hong Kong SAR",
    "hong kong": "China, Hong Kong SAR",
    "hong kong sar": "China, Hong Kong SAR",
    "china - macao sar": "China, Macao SAR",
    "china macao sar": "China, Macao SAR",
    "macao": "China, Macao SAR",
    "macao sar": "China, Macao SAR",
    "macau": "China, Macao SAR",
    "palestine, state of": "State of Palestine",
    "palestine state of": "State of Palestine",
    "state of palestine": "State of Palestine",
    "occupied palestinian territory": "State of Palestine",
    "west bank and gaza": "State of Palestine",
    "turkey": "Türkiye",
    "turkiye": "Türkiye",
    "czechia": "Czechia",
    "czech republic": "Czechia",
    "swaziland": "Eswatini",
    "the former yugoslav republic of macedonia": "North Macedonia",
    "tfyr macedonia": "North Macedonia",
    "republic of moldova": "Republic of Moldova",
    "moldova": "Republic of Moldova",
    "united republic of tanzania": "United Republic of Tanzania",
    "tanzania": "United Republic of Tanzania",
    "viet nam": "Viet Nam",
    "vietnam": "Viet Nam",
    "micronesia, federated states of": "Micronesia (Fed. States of)",
    "micronesia federated states of": "Micronesia (Fed. States of)",
    "federated states of micronesia": "Micronesia (Fed. States of)",
    "congo": "Congo",
    "democratic republic of the congo": "Democratic Republic of the Congo",
    "congo democratic republic of the": "Democratic Republic of the Congo",
    "congo, democratic republic of the": "Democratic Republic of the Congo",
    "drc": "Democratic Republic of the Congo",
    "cote divoire": "Côte d'Ivoire",
    "cote d ivoire": "Côte d'Ivoire",
    "ivory coast": "Côte d'Ivoire",
    "guinea bissau": "Guinea-Bissau",
    "sao tome and principe": "Sao Tome and Principe",
    "sao tome and principe": "Sao Tome and Principe",
    "united states of america": "United States of America",
    "united states": "United States of America",
    "usa": "United States of America",
    "united kingdom": "United Kingdom",
    "great britain": "United Kingdom",
    "russia": "Russian Federation",
    "russian federation": "Russian Federation",
    "syria": "Syrian Arab Republic",
    "syrian arab republic": "Syrian Arab Republic",
    "laos": "Lao People's Democratic Republic",
    "lao pdr": "Lao People's Democratic Republic",
    "lao peoples democratic republic": "Lao People's Democratic Republic",
    "lao people's democratic republic": "Lao People's Democratic Republic",
    "burma": "Myanmar",
    "east timor": "Timor-Leste",
    "timor leste": "Timor-Leste",
    "brunei": "Brunei Darussalam",
    "brunei darussalam": "Brunei Darussalam",
    "st kitts and nevis": "Saint Kitts and Nevis",
    "saint kitts and nevis": "Saint Kitts and Nevis",
    "st lucia": "Saint Lucia",
    "saint lucia": "Saint Lucia",
    "st vincent and the grenadines": "Saint Vincent and the Grenadines",
    "saint vincent and the grenadines": "Saint Vincent and the Grenadines",
    "st pierre and miquelon": "Saint Pierre and Miquelon",
    "saint pierre and miquelon": "Saint Pierre and Miquelon",
    "saint-barthelemy": "Saint Barthélemy",
    "saint barthelemy": "Saint Barthélemy",
    "saint-martin": "Saint Martin (French part)",
    "sint maarten": "Sint Maarten (Dutch part)",
    "netherlands antilles": "Netherlands Antilles",
    "united states virgin islands": "United States Virgin Islands",
    "us virgin islands": "United States Virgin Islands",
    "virgin islands united states": "United States Virgin Islands",
    "falkland islands malvinas": "Falkland Islands (Malvinas)",
    "taiwan": "China, Taiwan Province of China",
    "taiwan province of china": "China, Taiwan Province of China",
    "china taiwan province of china": "China, Taiwan Province of China",
    "holy see": "Holy See",
    "vatican": "Holy See",
    "vatican city": "Holy See",
    "reunion": "Réunion",
    "curacao": "Curaçao",
    "faroe islands": "Faroe Islands",
    "faeroe islands": "Faroe Islands",
    "macedonia": "North Macedonia",
    "north macedonia": "North Macedonia",
    "eswatini": "Eswatini",
    "cabo verde": "Cabo Verde",
    # DHS-only spellings / historical
    "kyrgyz republic": "Kyrgyzstan",
    "moldova republic of": "Republic of Moldova",
    "tanzania united republic of": "United Republic of Tanzania",
    "yemen republic of": "Yemen",
    "congo brazzaville": "Congo",
    "congo kinshasa": "Democratic Republic of the Congo",
    "west bank": "State of Palestine",
    "gaza": "State of Palestine",
    "congo democratic republic": "Democratic Republic of the Congo",
    "saint helena ex dep": "Saint Helena",
    "saint helena ex. dep.": "Saint Helena",
    "dem. people's republic of korea": "Dem. People's Republic of Korea",
    "dem. people's rep. of korea": "Dem. People's Republic of Korea",
    "korea, democratic people's republic of": "Dem. People's Republic of Korea",
    "st. vincent and the grenadines": "Saint Vincent and the Grenadines",
    "taiwan, province of china": "China, Taiwan Province of China",
}


def strip_accents(s: str) -> str:
    nfkd = unicodedata.normalize("NFKD", s)
    return "".join(ch for ch in nfkd if not unicodedata.combining(ch))


def normalize(name: str) -> str:
    s = strip_accents(name).lower()
    s = s.replace("&", " and ")
    s = s.replace("’", "'").replace("ʻ", "").replace("`", "")
    s = re.sub(r"[^a-z0-9]+", " ", s)
    s = re.sub(r"\bthe\b", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def alias_target(name: str) -> str:
    key = normalize(name)
    if key in ALIASES:
        return ALIASES[key]
    return name


def build_wpp_index(names: list[str]) -> dict[str, str]:
    """normalized → canonical WPP name. Last write wins only if identical."""
    index: dict[str, str] = {}
    for n in names:
        index[normalize(n)] = n
        # also index the alias target's normalization if we map onto this name
    # Add alias keys pointing at a WPP name that exists
    wpp_norm = {normalize(n): n for n in names}
    for src, target in ALIASES.items():
        tnorm = normalize(target)
        if tnorm in wpp_norm:
            index[src] = wpp_norm[tnorm]
        elif normalize(target) in {normalize(n) for n in names}:
            index[src] = target
    return index


def match_to_wpp(name: str, wpp_index: dict[str, str]) -> str | None:
    key = normalize(name)
    if key in wpp_index:
        return wpp_index[key]
    aliased = alias_target(name)
    akey = normalize(aliased)
    if akey in wpp_index:
        return wpp_index[akey]
    return None


def _build_alias_map() -> dict[str, str]:
    out: dict[str, str] = {}
    for k, v in _RAW_ALIASES.items():
        out[normalize(k)] = v
    return out


ALIASES: dict[str, str] = _build_alias_map()


def name_to_code_index(pairs: list[tuple]) -> dict[str, int]:
    """normalized name (and aliases) → country_code.

    `pairs` are (name, country_code) or (name, country_code, vintage).
    If one normalized name maps to two codes, the later vintage wins.
    Conflicts are recorded in .conflicts (attribute).
    """
    index: dict[str, int] = {}
    vintage_of: dict[str, int] = {}
    conflicts: list[tuple[str, int, int]] = []
    for row in pairs:
        name, code = row[0], int(row[1])
        vint = int(row[2]) if len(row) > 2 and row[2] is not None else 0
        key = normalize(name)
        if key in index and index[key] != code:
            conflicts.append((key, index[key], code))
            if vint >= vintage_of.get(key, 0):
                index[key] = code
                vintage_of[key] = vint
        elif key not in index or vint >= vintage_of.get(key, 0):
            index[key] = code
            vintage_of[key] = vint
    # aliases: resolve target to a code via any known name
    for src_key, target in ALIASES.items():
        tkey = normalize(target)
        if tkey in index:
            index[src_key] = index[tkey]
        else:
            # target may itself be a WPP name not yet seen under that spelling
            pass
    name_to_code_index.conflicts = conflicts
    return index


def match_name_to_code(name: str, index: dict[str, int]) -> int | None:
    key = normalize(name)
    if key in index:
        return index[key]
    aliased = alias_target(name)
    akey = normalize(aliased)
    return index.get(akey)
