from datetime import date

from depth_g0.dates import parse_census_date, parse_dhs_survey_label


def test_single_and_range_end_dates():
    assert parse_census_date("20 March 1987") == date(1987, 3, 20)
    assert parse_census_date("16-30 April 2008") == date(2008, 4, 30)
    assert parse_census_date("6 Nov.-15 Dec. 2019") == date(2019, 12, 15)
    assert parse_census_date("20 May-20 June 2009") == date(2009, 6, 20)
    assert parse_census_date("25 April - 5 June 2023") == date(2023, 6, 5)
    assert parse_census_date("25 December 2023 - 9 January 2024") == date(2024, 1, 9)
    assert parse_census_date("(P) 1 July 1990") == date(1990, 7, 1)
    assert parse_census_date("(H) 1 October 1988") == date(1988, 10, 1)
    assert parse_census_date("(1) 20 Nov.-5 Dec. 1994") == date(1994, 12, 5)
    assert parse_census_date("11 Octoer 1994") == date(1994, 10, 11)
    assert parse_census_date("February 2002") == date(2002, 2, 15)
    assert parse_census_date("1985-1989") == date(1989, 12, 31)


def test_planned_and_missing_skipped():
    assert parse_census_date("-") is None
    assert parse_census_date("") is None
    assert parse_census_date("(...)") is None
    assert parse_census_date("(11 August 2031)") is None
    assert parse_census_date("(2026)") is None
    assert parse_census_date("[2023]") is None


def test_dhs_labels():
    assert parse_dhs_survey_label("Afghanistan 2015") == ("Afghanistan", date(2015, 6, 30))
    assert parse_dhs_survey_label("Albania 2017-18") == ("Albania", date(2018, 6, 30))
    assert parse_dhs_survey_label("Bangladesh 1999-00 (5)") == ("Bangladesh", date(2000, 6, 30))
