from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = (ROOT / "README.md").read_text()


def test_first_paragraph_names_topdown_and_bans_first():
    first = README.strip().split("\n\n")[0]
    assert first.startswith("This is an internal, $0 lookup")
    assert "TopDown Econ" in first
    assert "https://topdownecon.com/wpp-accuracy" in first
    assert "does not claim to be first" in first
    assert "does not claim that WPP is inaccurate" in first
    # no un-negated first-claim in the whole file
    lowered = README.lower()
    assert "the first" not in lowered
    assert "we are first" not in lowered


def test_readme_has_required_disclosures():
    assert "n=1" in README
    assert "weak_guide" in README
    assert "shared-realized" in README or "same later revision" in README
    assert "5-year labels, not annual means" in README
    assert "period-length level gap is not itself forecast error" in README
    assert "F2 carries the only new information" in README
    assert "0.945" in README
    assert "0.2152" in README
    assert "0.7398" in README
    assert "Lead Innovator" in README
    assert "Internal only" in README
    say = (
        "Measured against WPP 2024 estimates, 2015-20 and 2020-25 (partial) errors "
        "ranked alike (ρ 0.74, CI 0.65–0.81); about half of that alignment tracks "
        "the shared 2024 revision (partial ρ 0.60 [0.47, 0.72] after removing it, "
        "post-hoc); against each vintage's own later estimates, the 2010s pair "
        "ranked only weakly alike (ρ 0.22, CI 0.06–0.36)."
    )
    assert say in README
    assert README.strip().split("**Headline:** ", 1)[1].startswith(say)
    safe = (
        "Among 200 countries, UN WPP medium-variant TFR errors in 2015-20 and "
        "2020-25 (partial), both measured against WPP 2024 estimates, ranked alike "
        "(Spearman 0.74, 95% CI 0.65–0.81); part of this reflects a shared later "
        "revision (0.60 after adjusting, post-hoc), and against independent later "
        "estimates an earlier pair ranked only weakly alike (0.22)."
    )
    assert safe in README
    # Say line is the same three-number sentence
    assert f'- Say: "{say}"' in README
