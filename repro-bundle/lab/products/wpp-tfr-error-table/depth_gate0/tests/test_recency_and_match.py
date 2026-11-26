from datetime import date

from depth_g0.match_names import build_wpp_index, match_to_wpp, normalize
from depth_g0.parse_census import CensusRecord
from depth_g0.parse_dhs import DhsSurvey
from depth_g0.recency import build_recency


def test_normalize_and_aliases():
    names = [
        "Cabo Verde",
        "Libya",
        "Côte d'Ivoire",
        "United States of America",
        "Türkiye",
        "China, Hong Kong SAR",
        "Dem. People's Republic of Korea",
        "Bolivia (Plurinational State of)",
        "Viet Nam",
        "United Republic of Tanzania",
        "State of Palestine",
        "Republic of Moldova",
        "Eswatini",
        "Guinea-Bissau",
    ]
    idx = build_wpp_index(names)
    assert match_to_wpp("Cape Verde", idx) == "Cabo Verde"
    assert match_to_wpp("Libya Arab Jamahiriya", idx) == "Libya"
    assert match_to_wpp("Ivory Coast", idx) == "Côte d'Ivoire"
    assert match_to_wpp("United States", idx) == "United States of America"
    assert match_to_wpp("Turkey", idx) == "Türkiye"
    assert match_to_wpp("China - Hong Kong SAR", idx) == "China, Hong Kong SAR"
    assert match_to_wpp("Korea, Democratic People's Republic of", idx) == "Dem. People's Republic of Korea"
    assert match_to_wpp("Bolivia", idx) == "Bolivia (Plurinational State of)"
    assert match_to_wpp("Vietnam", idx) == "Viet Nam"
    assert match_to_wpp("Tanzania", idx) == "United Republic of Tanzania"
    assert match_to_wpp("Palestine, State of", idx) == "State of Palestine"
    assert match_to_wpp("Moldova", idx) == "Republic of Moldova"
    assert match_to_wpp("Swaziland", idx) == "Eswatini"
    assert match_to_wpp("Guinea Bissau", idx) == "Guinea-Bissau"


def test_recency_uses_latest_pre_asof_and_prefers_dhs_if_later():
    wpp_pairs = [("Kenya", 404), ("Albania", 8)]
    census = [
        CensusRecord(
            name="Kenya",
            dates=[date(2009, 8, 31), date(2019, 8, 24)],
        )
    ]
    dhs = [
        DhsSurvey("Kenya", "Kenya 2014", "Standard DHS", date(2014, 6, 30)),
        DhsSurvey("Albania", "Albania 2017-18", "Standard DHS", date(2018, 6, 30)),
    ]
    rec, _ = build_recency(census, dhs, wpp_pairs, as_of=date(2019, 7, 1))
    assert rec[404].last_date == date(2014, 6, 30)
    assert rec[404].last_source == "dhs"
    assert rec[8].last_date == date(2018, 6, 30)
    # Kenya 2019 census is after as-of and must not count
    assert rec[404].last_date <= date(2019, 7, 1)
