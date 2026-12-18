import sys
import warnings
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
warnings.filterwarnings("ignore", category=UserWarning, module="openpyxl")


@pytest.fixture(scope="session")
def panel():
    from deprem_isg.panel import build_panel
    df, log = build_panel()
    return df, log


def cell(df, plaka, yil, col):
    s = df.loc[(df.plaka == plaka) & (df.yil == yil), col]
    assert len(s) == 1, (plaka, yil, col)
    return s.item()
