"""Assess numeric distribution changes with PSI and empirical KS distance."""
import bisect
import json
import math


def _finite(values):
    data = [float(x) for x in values]
    if not data or not all(math.isfinite(x) for x in data):
        raise ValueError("each sample must have finite, nonempty values")
    return data


def drift(reference, current, cut_points, smoothing=0.5):
    """Compare samples using fixed bins and symmetric additive smoothing."""
    ref, cur = sorted(_finite(reference)), sorted(_finite(current))
    cuts = [float(x) for x in cut_points]
    if not all(math.isfinite(x) for x in cuts) or any(
        a >= b for a, b in zip(cuts, cuts[1:])
    ):
        raise ValueError("cut_points must be finite and strictly increasing")
    if not math.isfinite(smoothing) or smoothing <= 0:
        raise ValueError("smoothing must be finite and positive")
    count = len(cuts) + 1

    def histogram(values):
        result = [0] * count
        for x in values:
            result[bisect.bisect_right(cuts, x)] += 1
        return result

    rh, ch = histogram(ref), histogram(cur)
    rp = [(x + smoothing) / (len(ref) + smoothing * count) for x in rh]
    cp = [(x + smoothing) / (len(cur) + smoothing * count) for x in ch]
    if not all(math.isfinite(x) and x > 0 for x in rp + cp):
        raise ValueError("smoothing caused numeric overflow or underflow")
    terms = [(c - r) * (math.log(c) - math.log(r)) for r, c in zip(rp, cp)]
    ks = max(
        abs(bisect.bisect_right(ref, x) / len(ref)
            - bisect.bisect_right(cur, x) / len(cur))
        for x in set(ref) | set(cur)
    )
    return {
        "reference_size": len(ref), "current_size": len(cur),
        "reference_counts": rh, "current_counts": ch,
        "cut_points": cuts, "smoothing": smoothing,
        "psi": math.fsum(terms), "ks_distance": ks,
    }


if __name__ == "__main__":
    print(json.dumps(drift([0, 1, 2, 3], [2, 3, 4, 5], [1.5, 3.5]), indent=2))
