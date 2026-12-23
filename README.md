# Population Drift

Compare two univariate numeric samples using Population Stability Index (PSI)
and the empirical two-sample Kolmogorov–Smirnov distance (KS). Uses the Python
standard library and accepts explicit fixed cut points.

## Usage (Python 3.10+)

    python population_drift.py
    python -m unittest -v

    from population_drift import drift
    result = drift([0, 1, 2], [1, 2, 3], cut_points=[1, 2])
    print(result["psi"], result["ks_distance"])

Cut points partition the full real line into half-open intervals; observations
equal to a boundary go in the upper bin. Each bin receives the same positive
pseudocount (0.5 by default), before normalizing each histogram. PSI is
the sum of (current share minus reference share) times their log ratio.
KS is the maximum absolute gap between empirical cumulative distributions.

## Scope

Fix cuts using prior reference data or domain knowledge; results can differ
with cut points and smoothing, particularly for small samples. KS is a distance,
not a significance test. Neither metric proves model degradation. No universal
drift alarm threshold is assumed.

MIT License.
