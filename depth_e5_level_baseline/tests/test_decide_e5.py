import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
from decide_e5 import decide_primary, ladder_primary, ladder_delta

def test_go(): assert decide_primary(0.25, 200) == "GO"
def test_equal_line_go(): assert decide_primary(0.1, 200) == "GO"
def test_kill(): assert decide_primary(0.0999, 200) == "KILL"
def test_small_n(): assert decide_primary(0.5, 99) == "NOT_EVALUABLE"
def test_nan(): assert decide_primary(float("nan"), 200) == "NOT_EVALUABLE"
def test_none(): assert decide_primary(None, 200) == "NOT_EVALUABLE"
def test_kill_wording(): assert "largely explained by TFR level" in ladder_primary("KILL", 0.20, 0.05, 0.35)
def test_kill_high_point_wording():
    w = ladder_primary("KILL", 0.28, 0.08, 0.47)
    assert "not evidence that level explains it" in w and "largely explained" not in w and "0.28 [0.08, 0.47]" in w
def test_kill_boundary(): assert "largely explained" in ladder_primary("KILL", 0.265, 0.05, 0.4)
def test_go_carries_ci(): assert "0.40 [0.25, 0.55]" in ladder_primary("GO", 0.40, 0.25, 0.55)
def test_posthoc_label():
    for c in ("GO", "KILL", "NOT_EVALUABLE"): assert "ost-hoc" in ladder_primary(c)
def test_delta_past(): assert ladder_delta(0.01, 0.3) == "PAST_BETTER"
def test_delta_level(): assert ladder_delta(-0.3, -0.01) == "LEVEL_BETTER"
def test_delta_null(): assert ladder_delta(-0.1, 0.1) == "NO_DETECTABLE_DIFFERENCE"
def test_delta_zero_edge(): assert ladder_delta(0.0, 0.2) == "NO_DETECTABLE_DIFFERENCE"
def test_delta_nan(): assert ladder_delta(float("nan"), 0.1) == "NOT_EVALUABLE"
