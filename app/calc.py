"""Validation and calculation for one group's runs (pure functions).

A run is a dict {quantity symbol: value}. The experiment's formula turns a run
into a result; a group's result is the mean of its runs.
"""
from dataclasses import dataclass
from statistics import mean, stdev

from .experiments import Experiment
from .formula import FormulaError, evaluate
from .i18n import _, g, in_sentence, num


def lc(label: str) -> str:
    """The translated label, ready to use inside a sentence."""
    return in_sentence(_(label))


@dataclass
class RunResult:
    index: int
    values: dict
    result: float


@dataclass
class GroupResult:
    runs: list
    mean: float
    sd: float | None
    rsd_percent: float | None


def _fmt(value: float, decimals: int) -> str:
    return num(value, decimals)


def run_result(values: dict, exp: Experiment, tree=None) -> float:
    tree = tree or exp.compiled_formula()
    scope = {c.key: c.value for c in exp.constants}
    scope.update(values)
    return evaluate(tree, scope)


def validate_run(values: dict, exp: Experiment, index: int) -> tuple[list, list]:
    """Return (errors, warnings) for one run. Errors block saving."""
    errors, warnings = [], []
    label = _("Run {i}", i=index)
    for q in exp.quantities:
        v = values.get(q.key)
        unit = f" {q.unit}" if q.unit else ""
        if v is None:
            errors.append(_("{run}: enter a number for {label}.", run=label, label=lc(q.label)))
            continue
        if q.min_value <= v <= q.max_value:
            continue
        if q.min_value <= v / 1000 <= q.max_value:
            errors.append(_("{run}: {label} {value}{unit} is too large. Was it entered in the "
                            "thousandth unit (for example mg instead of g)?",
                            run=label, label=lc(q.label), value=g(v), unit=unit))
        elif q.min_value <= v * 1000 <= q.max_value:
            errors.append(_("{run}: {label} {value}{unit} is too small. Was it entered in the "
                            "larger unit (for example L instead of mL)?",
                            run=label, label=lc(q.label), value=g(v), unit=unit))
        else:
            errors.append(_("{run}: {label} must be between {lo} and {hi}{unit}.",
                            run=label, label=lc(q.label), lo=g(q.min_value), hi=g(q.max_value),
                            unit=unit))
    if errors:
        return errors, warnings

    for a, b in exp.constraints:
        if values[a] <= values[b]:
            qa, qb = exp.quantity(a), exp.quantity(b)
            errors.append(_("{run}: {a} must be larger than {b}. Were the two values swapped?",
                            run=label, a=lc(qa.label), b=lc(qb.label)))
    if errors:
        return errors, warnings

    try:
        r = run_result(values, exp)
    except FormulaError as e:
        errors.append(f"{label}: {e}")
        return errors, warnings
    wide = 3 * exp.tolerance_percent / 100 * abs(exp.expected)
    if abs(r - exp.expected) > wide:
        unit = f" {exp.result_unit}" if exp.result_unit else ""
        warnings.append(_("{run}: {symbol} = {value}{unit} is far from the expected {expected}{unit}. "
                          "Check the values once more.", run=label, symbol=exp.result_symbol,
                          value=_fmt(r, exp.result_decimals), unit=unit, expected=g(exp.expected)))
    return errors, warnings


def evaluate_group(runs: list, exp: Experiment) -> GroupResult:
    tree = exp.compiled_formula()
    results = [RunResult(i, v, run_result(v, exp, tree)) for i, v in enumerate(runs, start=1)]
    values = [r.result for r in results]
    m = mean(values)
    sd = stdev(values) if len(values) > 1 else None
    rsd = abs(sd / m) * 100 if sd is not None and m else None
    return GroupResult(results, m, sd, rsd)
