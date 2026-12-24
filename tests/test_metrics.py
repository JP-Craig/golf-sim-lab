import pandas as pd
import pytest

from src.analytics.metrics import summarize_by_club


def test_club_summary():
    shots = pd.DataFrame(
        {
            "club": ["Driver", "Driver", "PW", "PW"],
            "carry_x_yds": [240, 260, 140, 160],
            "carry_y_yds": [-5, 5, -2, 2],
        }
    )

    result = summarize_by_club(shots).set_index("club")

    assert result.loc["Driver", "shot_count"] == 2
    assert result.loc["Driver", "avg_carry_yds"] == 250
    assert result.loc["Driver", "avg_offline_yds"] == 0
    assert result.loc["Driver", "std_carry_yds"] == pytest.approx(14.1421, rel=1e-5)
    assert result.loc["PW", "avg_carry_yds"] == 150
