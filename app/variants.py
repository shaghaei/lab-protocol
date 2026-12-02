"""Different substances in one course step.

A teacher can give different groups of a step different substances, for
example copper sulfate, magnesium sulfate and barium chloride hydrates in the
water-of-crystallization experiment. Each substance has its own expected result
and its own constants (here the molar mass of the anhydrous salt).

Groups with different substances cannot be compared on the result itself, so
the class comparison uses the relative deviation from each substance's expected
value, in percent. That puts all groups of the step on one scale: a group is
compared with the whole class, and the teacher sees which substance was
systematically harder.
"""
from dataclasses import replace

from .experiments import Constant, Experiment

MAX_VARIANTS = 6
REL_DECIMALS = 1


def for_variant(exp: Experiment, variant: dict | None) -> Experiment:
    """The experiment as one substance group sees it: its constants and expected value."""
    if not variant:
        return exp
    overrides = variant.get("constants", {})
    scale = abs(variant["expected"] / exp.expected) if exp.expected else 1
    return replace(
        exp,
        constants=[Constant(c.key, c.label, overrides.get(c.key, c.value), c.unit) for c in exp.constants],
        expected=variant["expected"],
        min_spread=exp.min_spread * scale,
    )


def variant_of(step: dict | None, group_code: str) -> dict | None:
    for v in (step or {}).get("variants", []):
        if group_code in v["groups"]:
            return v
    return None


def rel_dev(value: float, expected: float) -> float:
    """Deviation from the expected value in percent."""
    return (value / expected - 1) * 100


def rel_floor(exp: Experiment) -> float:
    """The smallest class spread in percent, from the experiment's absolute floor."""
    return abs(exp.min_spread / exp.expected) * 100 if exp.expected else 0.1


def form_rows(exp: Experiment) -> list:
    """Rows for the step form: the experiment's preset substances, or one empty row."""
    rows = []
    for v in exp.variants[:MAX_VARIANTS]:
        rows.append({"name": v["name"], "expected": f"{v['expected']:g}", "groups": [],
                     "constants": {c.key: f"{v.get('constants', {}).get(c.key, c.value):g}"
                                   for c in exp.constants}})
    target = max(3, min(len(rows) + 1, MAX_VARIANTS))
    while len(rows) < target:
        rows.append({"name": "", "expected": "", "groups": [],
                     "constants": {c.key: f"{c.value:g}" for c in exp.constants}})
    return rows


def read_form(form, exp: Experiment, course_groups: list) -> tuple:
    """Substances from the step form: (variants, problems, rows to show again)."""
    from .builder import num
    from .i18n import _
    out, problems, rows, seen = [], [], [], {}
    for i in range(1, MAX_VARIANTS + 1):
        name = (form.get(f"v{i}_name") or "").strip()
        groups = [g for g in form.getlist(f"v{i}_groups") if g in course_groups]
        raw = {c.key: (form.get(f"v{i}_c_{c.key}") or "").strip() for c in exp.constants}
        expected_raw = (form.get(f"v{i}_expected") or "").strip()
        rows.append({"name": name, "expected": expected_raw, "groups": groups, "constants": raw})
        if not name and not groups:
            continue
        label = name or _("Substance {i}", i=i)
        if not name:
            problems.append(_("Substance {i}: give it a name.", i=i))
        expected = num(expected_raw)
        if expected is None or expected == 0:
            problems.append(_("{name}: enter the expected result as a number other than zero.",
                              name=label))
        constants = {}
        for c in exp.constants:
            value = num(raw[c.key])
            if value is None:
                problems.append(_("{name}: enter {constant} as a number.", name=label,
                                  constant=_(c.label)))
            else:
                constants[c.key] = value
        if not groups:
            problems.append(_("{name}: choose at least one group.", name=label))
        for g in groups:
            if g in seen:
                problems.append(_("Group {code} has two substances: {a} and {b}.", code=g,
                                  a=seen[g], b=label))
            seen[g] = label
        out.append({"name": name, "expected": expected, "constants": constants, "groups": groups})
    if len(out) < 2 and not problems:
        problems.append(_("Give at least two substances, each with its groups. For one substance "
                          "for everybody, choose “Same substance for all groups”."))
    return out, problems, rows
