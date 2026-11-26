from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
PREREG = ROOT / "PREREG.md"
PREREG_SHA = ROOT / "PREREG.sha256"
FROZEN = "f35d861383c56aad20d9995827122253baa48e676334101e79c8d612d672d3b7"


@pytest.fixture(scope="session")
def root() -> Path:
    return ROOT
