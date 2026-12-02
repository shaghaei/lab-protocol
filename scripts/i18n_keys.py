"""List every English text that needs a German translation.

Sources: literal texts in `_()` / `_n()` calls in the Python code and the
templates, the texts of the built-in experiments and of the demo course.
Run `python -m scripts.i18n_keys` to see texts that still lack a translation.
"""
import ast
import re
from pathlib import Path

APP = Path(__file__).resolve().parent.parent / "app"
TEMPLATE_CALL = re.compile(r'\b_n?\(\s*"((?:[^"\\]|\\.)*)"(?:\s*,\s*"((?:[^"\\]|\\.)*)")?')


def _strings(node) -> list:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return [node.value]
    if isinstance(node, ast.IfExp):
        return _strings(node.body) + _strings(node.orelse)
    return []


def from_python() -> set:
    keys = set()
    for path in APP.glob("*.py"):
        if path.name.startswith("i18n"):
            continue
        for node in ast.walk(ast.parse(path.read_text())):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                if node.func.id == "_" and node.args:
                    keys.update(_strings(node.args[0]))
                elif node.func.id == "_n" and len(node.args) >= 2:
                    keys.update(_strings(node.args[0]) + _strings(node.args[1]))
    return keys


def from_templates() -> set:
    keys = set()
    for path in (APP / "templates").glob("*.html"):
        for m in TEMPLATE_CALL.finditer(path.read_text()):
            keys.update(k for k in m.groups() if k)
    return keys


def from_content() -> set:
    from app.analysis import CAUSES_SPREAD
    from app.experiments import BUILTINS, CATEGORIES, TEMPLATES
    from app.main import KIND_LABELS
    keys = set(CATEGORIES) | set(CAUSES_SPREAD) | {v[0] for v in KIND_LABELS.values()}
    keys |= {label for label, _base in TEMPLATES.values()}
    for e in BUILTINS:
        keys |= {e.title, e.summary, e.result_label, *e.procedure, *e.causes_low, *e.causes_high}
        keys |= {q.label for q in e.quantities} | {q.help_text for q in e.quantities if q.help_text}
        keys |= {c.label for c in e.constants}
    keys |= {"Demo course: acid-base chain", "Find the factor of our NaOH solution",
             "Acetic acid in the class vinegar", "Water of crystallization of four salts"}
    return keys


def all_keys() -> set:
    return {k for k in from_python() | from_templates() | from_content() if k.strip()}


if __name__ == "__main__":
    from app.i18n_de import DE
    missing = sorted(all_keys() - set(DE))
    for k in missing:
        print(repr(k))
    print(f"{len(missing)} of {len(all_keys())} texts have no German translation.")
