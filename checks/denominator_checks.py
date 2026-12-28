"""Item-8c numeric consistency checks for the denominator rubric.

No third-party dependencies. Each check returns a dict with a boolean
``consistent`` flag and the recomputed values, so an auditor can record
the evidence anchor next to the result. A failed check is a signal to
inspect and request an explanation, never proof of misconduct: rounding,
shared controls, derived values, and transcription error explain most
flags.
"""

import math


def percent_check(numerator, denominator, reported_percent, decimals=1):
    """Check a reported percentage against its numerator and denominator."""
    if denominator == 0:
        return {"consistent": False, "reason": "denominator is zero"}
    exact = 100.0 * numerator / denominator
    rounded = round(exact, decimals)
    return {
        "consistent": rounded == round(reported_percent, decimals),
        "exact_percent": exact,
        "rounded_percent": rounded,
        "reported_percent": reported_percent,
    }


def _norm_sf(z):
    return 0.5 * math.erfc(z / math.sqrt(2.0))


def ratio_ci_p_check(estimate, ci_low, ci_high, reported_p=None, alpha=0.05):
    """Check a ratio estimate (RR/OR/HR) CI for log-symmetry and p-value.

    Assumes a Wald interval on the log scale, the common default. A
    profile-likelihood or exact interval may legitimately be asymmetric.
    """
    if min(estimate, ci_low, ci_high) <= 0:
        return {"consistent": False, "reason": "ratio values must be positive"}
    log_est, log_lo, log_hi = map(math.log, (estimate, ci_low, ci_high))
    midpoint = 0.5 * (log_lo + log_hi)
    se = (log_hi - log_lo) / (2 * 1.959964)
    z = log_est / se if se > 0 else float("inf")
    p = 2 * _norm_sf(abs(z))
    result = {
        "log_midpoint": midpoint,
        "log_estimate": log_est,
        "midpoint_gap": abs(midpoint - log_est),
        "recomputed_p": p,
        "ci_excludes_null": ci_low > 1.0 or ci_high < 1.0,
    }
    result["consistent"] = result["midpoint_gap"] < 0.02
    if reported_p is not None:
        result["reported_p"] = reported_p
        result["p_consistent"] = (p < alpha) == (reported_p < alpha)
        result["consistent"] = result["consistent"] and result["p_consistent"]
    return result


def p_from_correlation(r, n):
    """Two-sided p-value for a Pearson/Spearman correlation via t approx."""
    if n <= 2 or abs(r) >= 1:
        return {"consistent": False, "reason": "need n > 2 and |r| < 1"}
    t = r * math.sqrt((n - 2) / (1 - r * r))
    df = n - 2
    # Regularised incomplete beta for the t distribution tail.
    x = df / (df + t * t)
    p = _betainc(df / 2.0, 0.5, x)
    return {"t": t, "df": df, "recomputed_p": p}


def correlation_p_check(r, n, reported_p, alpha=0.05):
    """Flag an impossible (r, p, n) triple, e.g. r=0.76, p=0.045, n=48."""
    out = p_from_correlation(r, n)
    if "recomputed_p" not in out:
        return out
    out["reported_p"] = reported_p
    same_side = (out["recomputed_p"] < alpha) == (reported_p < alpha)
    # Magnitude: a reported p of 0.045 cannot come from a recomputed
    # p of 1e-10, even though both are "significant".
    ratio = out["recomputed_p"] / reported_p if reported_p > 0 else float("inf")
    out["p_ratio"] = ratio
    out["consistent"] = same_side and 0.01 <= ratio <= 100
    return out


def _betainc(a, b, x):
    """Regularised incomplete beta I_x(a, b), Numerical Recipes betacf."""
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    lbeta = math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
    front = math.exp(lbeta + a * math.log(x) + b * math.log(1 - x))
    if x < (a + 1) / (a + b + 2):
        return front * _betacf(a, b, x) / a
    return 1 - front * _betacf(b, a, 1 - x) / b


def _betacf(a, b, x, iterations=200, eps=3e-14):
    qab, qap, qam = a + b, a + 1, a - 1
    c = 1.0
    d = 1 - qab * x / qap
    if abs(d) < 1e-300:
        d = 1e-300
    d = 1 / d
    h = d
    for m in range(1, iterations + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1 + aa * d
        if abs(d) < 1e-300:
            d = 1e-300
        c = 1 + aa / c
        if abs(c) < 1e-300:
            c = 1e-300
        d = 1 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1 + aa * d
        if abs(d) < 1e-300:
            d = 1e-300
        c = 1 + aa / c
        if abs(c) < 1e-300:
            c = 1e-300
        d = 1 / d
        delta = d * c
        h *= delta
        if abs(delta - 1) < eps:
            break
    return h


def series_relation(series_a, series_b, tol=1e-6):
    """Detect identical, shifted, or constant-ratio numeric series.

    Returns the relation found, or None. Shared controls and unit
    conversions legitimately produce these patterns; record the context
    before treating a hit as an anomaly.
    """
    if len(series_a) != len(series_b) or len(series_a) < 3:
        return None
    if all(abs(a - b) <= tol for a, b in zip(series_a, series_b)):
        return {"relation": "identical"}
    diffs = [b - a for a, b in zip(series_a, series_b)]
    if max(diffs) - min(diffs) <= tol:
        return {"relation": "constant_shift", "shift": diffs[0]}
    if all(a != 0 for a in series_a):
        ratios = [b / a for a, b in zip(series_a, series_b)]
        if max(ratios) - min(ratios) <= tol:
            return {"relation": "constant_ratio", "ratio": ratios[0]}
    return None
