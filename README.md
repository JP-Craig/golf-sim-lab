# Golf Simulation Lab

Python-based golf ball flight simulator that uses numerical physics and Monte Carlo sampling to analyze how variations in launch conditions affect carry distance and shot dispersion.

**600 simulated shots · 3 clubs · 3D trajectories**

## Simulation results

| Club | Avg. carry | Carry SD | Lateral SD |
|---|---:|---:|---:|
| Driver | 234.4 yd | 19.7 yd | 4.5 yd |
| 7-iron | 191.0 yd | 13.5 yd | 3.8 yd |
| PW | 157.5 yd | 11.3 yd | 3.2 yd |

![Simulated shot dispersion scatter plot comparing driver, 7-iron, and pitching wedge](docs/shot-dispersion.png)

*Simulated carry and lateral dispersion: 200 Monte Carlo trials per club. Results come from the [committed notebook](notebooks/01_shot_dispersion_analyzer.ipynb)'s sample inputs, not validated launch-monitor measurements.*

## How it works

1. Load sample shot data and convert units.
2. Calculate initial velocity components from launch angles.
3. Numerically simulate flight with gravity, simplified drag, lift and spin-axis curvature.
4. Sample variations in ball speed, launch angle and azimuth to model shot dispersion.
5. Aggregate club-level statistics with Pandas and visualize trajectories with Matplotlib.

**Stack:** Python, NumPy, Pandas, Matplotlib, Jupyter.

## Engineering roadmap

- Add reproducible random seeds and physics unit tests.
- Validate the model against real launch-monitor data.
- Build an interactive shot-analysis dashboard.
