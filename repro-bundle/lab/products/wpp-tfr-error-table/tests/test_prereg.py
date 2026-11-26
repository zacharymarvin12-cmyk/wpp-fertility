import hashlib
from pathlib import Path

from tests.conftest import FROZEN, PREREG, PREREG_SHA


def test_prereg_hash_still_frozen():
    digest = hashlib.sha256(PREREG.read_bytes()).hexdigest()
    recorded = PREREG_SHA.read_text().split()[0]
    assert digest == FROZEN
    assert recorded == FROZEN


def test_prereg_still_has_forward_windows_and_seed():
    text = PREREG.read_text()
    assert "seed **20261119**" in text
    assert "WPP **2017** → **2015-2020**" in text
    assert "WPP **2019** → **2020-2025**" in text
    assert "2016, 2017, 2018, 2019, 2020" in text
    assert "2021, 2022, 2023" in text
    assert "CI lower bound ≥ 0.3" in text
    assert "CI upper bound < 0.3" in text
    assert "ITERATE once" in text
    assert "may not change the realized rule or the universe" in text
