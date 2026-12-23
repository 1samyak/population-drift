# Population Drift

When a production feature starts to look different from the reference data, check the change using fixed bins and the maximum distance between the two empirical distributions.

```python
from population_drift import drift

result = drift([0, 1, 2], [1, 2, 3], cut_points=[1, 2])
print(result["psi"], result["ks_distance"])
```

The maximum empirical cumulative-distribution difference (KS distance) doesn't depend on bins. Population Stability Index (PSI), by contrast, compares binned proportions. An equal positive pseudocount, 0.5 by default, is applied to each bin before computing the PSI.

Try the command-line demonstration:

```bash
python population_drift.py
python -m unittest -v
```

Reference counts `[2, 2, 0]` and current counts `[0, 2, 2]` yield PSI about 1.1705 and KS distance 0.5 with the sample's cuts and smoothing.

Choose finite, strictly increasing cut points from reference data or domain knowledge and hold them fixed across audits. Scores exactly at a cut go to the upper bin. The bins cover the entire real line.

Neither score proves performance degradation, and there is no universal PSI alarm threshold. KS is reported as a distance, not a significance test. Both samples must be finite and nonempty. Python 3.10+, no dependencies.

MIT license.
