"""Class comparison, outlier flags, station analysis and likely causes.

All checks are rule-based and deterministic, and work for any experiment
definition. Each finding names the rule that produced it.
"""
from dataclasses import dataclass, field
from itertools import combinations
from math import sqrt
from statistics import median

from .calc import GroupResult, run_result
from .experiments import Experiment
from .formula import FormulaError
from .i18n import _, g, in_sentence, num

Z_LIMIT = 3.0           # robust z-score above which a group counts as an outlier
MIN_CLASS_SIZE = 5      # below this, no class comparison is made
MIN_STATION_SIZE = 3    # below this, no station comparison is made
SWAP_TRIGGER = 0.01     # minimum relative distance of a run from the others to try the typo check
SWAP_TOLERANCE = 0.003  # minimum relative agreement required after a digit swap

CAUSES_SPREAD = [
    "The endpoint or reading was judged differently between runs.",
    "Reading error (parallax, a drop hanging at the tip, balance not settled).",
    "A value written down or typed incorrectly.",
]


@dataclass
class ClassStats:
    n: int
    median: float
    spread: float  # robust SD: 1.4826 * MAD, at least the experiment's min_spread


@dataclass
class Finding:
    kind: str   # digit_swap, spread, outlier_low, outlier_high, station, outside_expected
    message: str
    rule: str
    causes: list = field(default_factory=list)


def lc(label: str) -> str:
    """The translated label, ready to use inside a sentence (keeps acronyms like KHP)."""
    return in_sentence(_(label))


def fmt(exp: Experiment, value: float, signed: bool = False) -> str:
    unit = f" {exp.result_unit}" if exp.result_unit else ""
    return f"{num(value, exp.result_decimals, signed)}{unit}"


def class_stats(means: list, exp: Experiment, floor: float | None = None) -> ClassStats | None:
    """Median and robust spread of the group results. `floor` replaces the experiment's
    smallest spread, for comparisons on another scale (percent deviation)."""
    if len(means) < MIN_CLASS_SIZE:
        return None
    med = median(means)
    mad = median(abs(v - med) for v in means)
    return ClassStats(len(means), med, max(1.4826 * mad, exp.min_spread if floor is None else floor))


def pct(value: float) -> str:
    """A signed percentage, for deviations from the expected value."""
    return f"{num(value, 1, signed=True)} %"


def robust_z(value: float, stats: ClassStats) -> float:
    return (value - stats.median) / stats.spread


def station_deviations(by_station: dict, stats: ClassStats) -> dict:
    """{station: (median, deviation, flagged)}; flagged beyond 3 standard errors of a median."""
    out = {}
    for station, values in sorted(by_station.items()):
        if len(values) < MIN_STATION_SIZE:
            continue
        med = median(values)
        dev = med - stats.median
        limit = Z_LIMIT * 1.253 * stats.spread / sqrt(len(values))
        out[station] = (med, dev, abs(dev) > limit)
    return out


def swapped_variants(value: float, decimals: int) -> list:
    """All values reachable by swapping two different digits of the value as written."""
    text = f"{value:.{decimals}f}"
    positions = [i for i, ch in enumerate(text) if ch.isdigit()]
    out = []
    for i, j in combinations(positions, 2):
        if text[i] == text[j]:
            continue
        chars = list(text)
        chars[i], chars[j] = chars[j], chars[i]
        out.append((float("".join(chars)), "".join(chars)))
    return out


def find_digit_swap(group: GroupResult, exp: Experiment) -> Finding | None:
    """Check whether one run agrees with the others after swapping two digits of one value."""
    runs = group.runs
    if len(runs) < 3:
        return None
    # Scale both limits with the run-to-run noise the experiment allows, so a
    # noisy method does not produce typo suspicions from ordinary scatter.
    trigger = max(SWAP_TRIGGER, 2 * exp.max_rsd_percent / 100)
    tolerance = max(SWAP_TOLERANCE, exp.max_rsd_percent / 100 / 2)
    tree = exp.compiled_formula()
    # Only the run furthest from the median of all runs is a candidate; the
    # reference is then the median of the remaining runs.
    centre = median(o.result for o in runs)
    r = max(runs, key=lambda o: abs(o.result - centre))
    ref = median(o.result for o in runs if o is not r)
    if ref and abs(r.result - ref) / abs(ref) >= trigger:
        for q in exp.quantities:
            original = r.values[q.key]
            for new_value, new_text in swapped_variants(original, q.decimals):
                if not q.min_value <= new_value <= q.max_value:
                    continue
                trial = dict(r.values, **{q.key: new_value})
                if any(trial[a] <= trial[b] for a, b in exp.constraints):
                    continue
                try:
                    new_result = run_result(trial, exp, tree)
                except FormulaError:
                    continue
                if abs(new_result - ref) / abs(ref) < tolerance:
                    unit = f" {q.unit}" if q.unit else ""
                    return Finding(
                        "digit_swap",
                        _("Run {i}: {label} {old}{unit} may be a typo for {new}{unit}. With "
                          "{new}{unit} this run gives {symbol} = {result}, in line with the other "
                          "runs.", i=r.index, label=lc(q.label),
                          old=num(original, q.decimals), new=num(new_value, q.decimals), unit=unit,
                          symbol=exp.result_symbol, result=fmt(exp, new_result)),
                        _("Swapping two digits of one value makes this run agree with the others "
                          "within {tol} %.", tol=num(tolerance * 100, 1)),
                    )
    return None


def assess_group(group: GroupResult, station: int, stats: ClassStats | None,
                 stations: dict, exp: Experiment, rel: float | None = None,
                 variant: str = "") -> list:
    """All findings for one group, most specific first.

    With `rel` (the group's deviation from its substance's expected value, in percent),
    the class and station comparison use that common scale instead of the result itself.
    """
    findings = []
    swap = find_digit_swap(group, exp)
    if swap:
        findings.append(swap)

    if group.rsd_percent is not None and group.rsd_percent > exp.max_rsd_percent:
        findings.append(Finding(
            "spread",
            _("The runs disagree: relative standard deviation {rsd} %.",
              rsd=num(group.rsd_percent, 2)),
            _("RSD above {limit} % between the runs of one group.", limit=g(exp.max_rsd_percent)),
            [] if swap else [_(c) for c in CAUSES_SPREAD],
        ))

    if stats is not None:
        z = robust_z(group.mean if rel is None else rel, stats)
        st = stations.get(station)
        dev = (fmt(exp, st[1], signed=True) if rel is None else pct(st[1])) if st else ""
        if st and st[2] and abs(z) <= Z_LIMIT:
            findings.append(Finding(
                "station",
                _("Station {station} stands out: the median of its groups is {dev} against the "
                  "class. Your result may be affected by the equipment.", station=station, dev=dev),
                _("Station median beyond three standard errors of the class median."),
                [_("Check the balance, burette or glassware at this station with the assistant.")],
            ))
        if abs(z) > Z_LIMIT:
            high = z > 0
            causes = [_(c) for c in (exp.causes_high if high else exp.causes_low)]
            if st and st[2] and (st[1] > 0) == high:
                causes.insert(0, _("Equipment at station {station}: the median of all groups at "
                                   "this station is also high ({dev} against the class)." if high
                                   else "Equipment at station {station}: the median of all groups "
                                   "at this station is also low ({dev} against the class).",
                                   station=station, dev=dev))
            if swap:
                causes = [_("See the possible typo above first.")]
            if rel is None:
                message = _("{symbol} = {value} is higher than the class (median {median}, robust z = {z})."
                            if high else
                            "{symbol} = {value} is lower than the class (median {median}, robust z = {z}).",
                            symbol=exp.result_symbol, value=fmt(exp, group.mean),
                            median=fmt(exp, stats.median), z=num(z, 1, signed=True))
            else:
                message = _("{symbol} = {value} is {dev} from the expected {expected} for {variant}. "
                            "That is higher than the class, whose groups typically lie {median} "
                            "from their expected value (robust z = {z})." if high else
                            "{symbol} = {value} is {dev} from the expected {expected} for {variant}. "
                            "That is lower than the class, whose groups typically lie {median} "
                            "from their expected value (robust z = {z}).",
                            symbol=exp.result_symbol, value=fmt(exp, group.mean), dev=pct(rel),
                            expected=g(exp.expected), variant=variant, median=pct(stats.median),
                            z=num(z, 1, signed=True))
            findings.append(Finding(
                "outlier_high" if high else "outlier_low",
                message,
                _("Robust z-score beyond ±{limit} against {n} groups.", limit=g(Z_LIMIT), n=stats.n),
                causes,
            ))

    if not exp.expected_min <= group.mean <= exp.expected_max:
        findings.append(Finding(
            "outside_expected",
            _("{symbol} = {value} is outside the usual range {lo} to {hi}.",
              symbol=exp.result_symbol, value=fmt(exp, group.mean), lo=fmt(exp, exp.expected_min),
              hi=fmt(exp, exp.expected_max)),
            _("Result more than {tol} % away from the expected {expected}.",
              tol=g(exp.tolerance_percent), expected=g(exp.expected)),
        ))
    return findings
