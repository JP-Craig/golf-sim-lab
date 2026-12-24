import numpy as np
import pytest

from src.physics.ballistics import (
    simulate_flight,
    simulate_shots,
)


def test_trajectory_shape_and_landing():
    traj = simulate_flight(50, 0, 25)

    assert traj.ndim == 2
    assert traj.shape[1] == 3
    assert np.isfinite(traj).all()
    assert traj[:, 2].max() > 0
    assert traj[-1, 2] <= 0
    assert traj[-1, 0] > 0


def test_straight_shot_has_no_lateral_drift():
    traj = simulate_flight(50, 0, 25)

    assert traj[:, 1] == pytest.approx(0, abs=1e-9)


def test_opposite_spin_axes_mirror_curvature():
    left = simulate_flight(50, 0, 25, spin_axis=-0.1)
    right = simulate_flight(50, 0, 25, spin_axis=0.1)

    assert right[-1, 1] > 0
    assert left[-1, 1] < 0
    assert left[-1, 1] == pytest.approx(-right[-1, 1])


def test_simulate_shots_count(monkeypatch):
    # Remove randomness to isolate the simulation.
    monkeypatch.setattr(
        np.random,
        "normal",
        lambda mean, std: mean,
    )
    row = {
        "ball_speed_mps": 60,
        "launch_angle_rad": 0.2,
        "azimuth_rad": 0.0,
        "spin_axis_deg": 0.0,
    }

    shots = simulate_shots(row, n=10)

    assert shots.shape == (10, 2)
    assert np.isfinite(shots).all()
    assert np.allclose(shots, shots[0])
