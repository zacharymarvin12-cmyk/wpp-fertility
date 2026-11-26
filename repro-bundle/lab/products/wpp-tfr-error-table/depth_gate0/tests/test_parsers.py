from datetime import date

from depth_g0.parse_census import parse_census_html
from depth_g0.parse_dhs import parse_dhs_html


CENSUS_SNIPPET = """
<div class="row">
  <div class="col-md-2">Algeria</div>
  <div class="col-md-2">20 March 1987</div>
  <div class="col-md-2">25 June 1998</div>
  <div class="col-md-2">16-30 April 2008</div>
  <div class="col-md-2">25 September 2022</div>
  <div class="col-md-2">(...)</div>
</div>
<div class="row">
  <div class="col-md-2">Mayotte</div>
  <div class="col-md-2">-</div>
  <div class="col-md-2">-</div>
  <div class="col-md-2">31 Jul.-27 Aug. 2007</div>
  <div class="col-md-2">5 Sep.-2 Oct. 2017</div>
  <div class="col-md-2">(...)</div>
</div>
<div class="row">
  <div class="col-md-2"></div>
  <div class="col-md-2"></div>
  <div class="col-md-2"></div>
  <div class="col-md-2">21 August 2012</div>
  <div class="col-md-2"></div>
  <div class="col-md-2"></div>
</div>
<div class="row">
  <div class="col-md-2">AFRICA Countries or areas Kenya</div>
  <div class="col-md-2">(P) 24 August 1989</div>
  <div class="col-md-2">24 August 1999</div>
  <div class="col-md-2">24-31 August 2009</div>
  <div class="col-md-2">24 August 2019</div>
  <div class="col-md-2">(24 August 2029)</div>
</div>
"""

DHS_SNIPPET = """
<table>
<tr><th>Survey</th><th>Type</th><th>Phase</th><th>Recode</th>
<th>Survey Datasets</th><th>GPS Datasets</th>
<th>HIV/Other Biomarkers Datasets</th><th>SPA Datasets</th></tr>
<tr><td>Afghanistan 2018-19</td><td>SPA</td><td>DHS-7</td><td>--</td>
<td>Not Applicable</td><td>Data Available</td><td>Not Collected</td><td>Data Available</td></tr>
<tr><td>Afghanistan 2015</td><td>Standard DHS</td><td>DHS-7</td><td>DHS-7</td>
<td>Data Available</td><td>Not Distributed</td><td>Not Collected</td><td>Not Applicable</td></tr>
<tr><td>Albania 2017-18</td><td>Standard DHS</td><td>DHS-7</td><td>DHS-7</td>
<td>Data Available</td><td>Data Available</td><td>Not Collected</td><td>Not Applicable</td></tr>
<tr><td>Burundi 2016-17</td><td>Continuous DHS</td><td>DHS-7</td><td>DHS-7</td>
<td>Data Available</td><td>Data Available</td><td>Not Collected</td><td>Not Applicable</td></tr>
<tr><td>Cameroon 2022</td><td>MIS</td><td>DHS-8</td><td>DHS-8</td>
<td>Data Available</td><td>Data Available</td><td>Not Collected</td><td>Not Applicable</td></tr>
</table>
"""


def test_census_snippet_keeps_mayotte_and_continuation():
    recs = {r.name: r for r in parse_census_html(CENSUS_SNIPPET)}
    assert "Mayotte" in recs
    assert "Algeria" in recs
    assert "Kenya" in recs
    assert date(2017, 10, 2) in recs["Mayotte"].dates
    assert date(2012, 8, 21) in recs["Mayotte"].dates  # continuation row
    assert date(2022, 9, 25) in recs["Algeria"].dates
    assert date(2019, 8, 24) in recs["Kenya"].dates
    assert date(2029, 8, 24) not in recs["Kenya"].dates  # planned skipped


def test_dhs_includes_standard_and_continuous_excludes_spa_mis():
    surveys = parse_dhs_html(DHS_SNIPPET)
    types = {s.typ for s in surveys}
    labels = {s.label for s in surveys}
    assert "Standard DHS" in types
    assert "Continuous DHS" in types
    assert "SPA" not in types
    assert "MIS" not in types
    assert "Afghanistan 2015" in labels
    assert "Afghanistan 2018-19" not in labels
    alb = next(s for s in surveys if s.country_name == "Albania")
    assert alb.end_date == date(2018, 6, 30)


MACAO_CYPRUS = """
<div class="row">
  <div class="col-md-2">China - Macao SAR</div>
  <div class="col-md-2">30 August 1991</div>
  <div class="col-md-2">23 August 2001</div>
  <div class="col-md-2">19 August 2006</div>
  <div class="col-md-2">7-21 August 2016</div>
  <div class="col-md-2">(2026)</div>
</div>
<div class="row">
  <div class="col-md-2"></div>
  <div class="col-md-2"></div>
  <div class="col-md-2"></div>
  <div class="col-md-2">12-26 August 2011</div>
  <div class="col-md-2">7 August 2021</div>
  <div class="col-md-2"></div>
</div>
<div class="row">
  <div class="col-md-2">Cyprus</div>
  <div class="col-md-2">1 October 1992</div>
  <div class="col-md-2">1 October 2001</div>
  <div class="col-md-2">1 October 2011</div>
  <div class="col-md-2">1 October 2021</div>
  <div class="col-md-2">(2031)</div>
</div>
"""


def test_midround_date_is_not_a_country_and_does_not_swallow_cyprus():
    recs = parse_census_html(MACAO_CYPRUS)
    names = [r.name for r in recs]
    assert "Cyprus" in names
    assert "China - Macao SAR" in names
    assert not any(any(ch.isdigit() for ch in n) for n in names)
    macao = next(r for r in recs if r.name == "China - Macao SAR")
    assert date(2011, 8, 26) in macao.dates
