"""Different substances in one course step."""
import csv
import io
import random
import re

import pytest
from fastapi.testclient import TestClient

from app import variants
from app.calc import evaluate_group
from app.experiments import HYDRATE
from app.synthetic import sim_hydrate


@pytest.fixture()
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("LAB_DB", str(tmp_path / "test.db"))
    monkeypatch.setenv("LAB_SECRET", "test-secret")
    from app.main import app
    with TestClient(app) as c:
        yield c


def teacher(client, code="demo-acid-base", password="demo-teacher"):
    client.post("/courses/join", data={"code": code, "password": password})


def new_course(client, groups=8):
    r = client.post("/courses/new", data={"name": "Salts", "n_groups": str(groups), "stations": "4",
                                         "teacher_password": "teach123", "class_password": "class123"},
                    follow_redirects=False)
    return r.headers["location"].split("/")[2].split("?")[0]


def test_each_substance_uses_its_own_constants():
    mg = HYDRATE.variants[1]
    exp = variants.for_variant(HYDRATE, mg)
    assert exp.expected == 7 and {c.key: c.value for c in exp.constants}["M_salt"] == 120.37
    rng = random.Random(1)
    runs = [sim_hydrate(rng, None, 120.37, 7) for _ in range(2)]
    assert abs(evaluate_group(runs, exp).mean - 7) < 0.2
    # calculated with copper sulfate's molar mass the same weighings give a wrong x
    assert abs(evaluate_group(runs, HYDRATE).mean - 7) > 1
    assert variants.rel_dev(6.3, 7) == pytest.approx(-10)


def test_demo_step_flags_the_magnesium_groups(client):
    teacher(client)
    page = client.get("/c/demo-acid-base")
    assert "Water of crystallization of four salts" in page.text
    assert "MgSO₄·7H₂O" in page.text and "BaCl₂·2H₂O" in page.text
    cls = client.get("/c/demo-acid-base/s/3/class").text
    assert "Substances compared" in cls
    rows = list(csv.DictReader(io.StringIO(client.get("/c/demo-acid-base/s/3/export.csv").text)))
    flagged = {r["group"] for r in rows if "outlier_low" in r["findings"]}
    assert flagged == {"G04", "G05"}
    assert {r["substance"] for r in rows if r["group"] == "G07"} == {"BaCl₂·2H₂O"}


def test_entry_uses_the_group_substance(client):
    teacher(client)
    rng = random.Random(7)
    runs = [sim_hydrate(rng, None, 136.14, 2) for _ in range(2)]
    form = {"group_code": "G12", "station": "3",
            **{f"{k}_{i}": str(v) for i, run in enumerate(runs, start=1) for k, v in run.items()}}
    r = client.post("/c/demo-acid-base/s/3/new", data=form, follow_redirects=False)
    assert r.status_code == 303
    page = client.get(r.headers["location"]).text
    assert "CaSO₄·2H₂O" in page
    assert "x = 2.0" in page or "x =</span>2.0" in page or "2.00" in page
    assert "Lower than the class" not in page


def test_teacher_creates_a_substance_step(client):
    code = new_course(client)
    form = {"experiment": "hydrate-water", "mode": "substances", "title": "Two salts",
            "v1_name": "CuSO₄·5H₂O", "v1_expected": "5", "v1_c_M_H2O": "18.015", "v1_c_M_salt": "159.61",
            "v2_name": "MgSO₄·7H₂O", "v2_expected": "7", "v2_c_M_H2O": "18.015", "v2_c_M_salt": "120,37"}
    data = {**form, "v1_groups": ["G01", "G02", "G03", "G04"], "v2_groups": ["G05", "G06", "G07", "G08"]}
    r = client.post(f"/c/{code}/steps/new", data=data, follow_redirects=False)
    assert r.status_code == 303
    home = client.get(f"/c/{code}").text
    assert "Two salts" in home and "2 substances" in home
    step_id = re.search(rf"/c/{code}/s/(\d+)/new", home).group(1)
    entry = client.get(f"/c/{code}/s/{step_id}/new").text
    assert "Substances in this step" in entry and "G05, G06, G07, G08" in entry


def test_substance_form_problems(client):
    code = new_course(client)
    data = {"experiment": "hydrate-water", "mode": "substances",
            "v1_name": "A", "v1_expected": "5", "v1_c_M_H2O": "18", "v1_c_M_salt": "x",
            "v1_groups": ["G01"], "v2_name": "", "v2_expected": "0", "v2_groups": ["G01"]}
    r = client.post(f"/c/{code}/steps/new", data=data)
    assert r.status_code == 400
    for text in ["A: enter Molar mass of the anhydrous salt as a number.",
                 "Substance 2: give it a name.", "Group G01 has two substances"]:
        assert text in r.text, text


def test_one_substance_is_not_enough(client):
    code = new_course(client)
    data = {"experiment": "hydrate-water", "mode": "substances", "v1_name": "A",
            "v1_expected": "5", "v1_c_M_H2O": "18", "v1_c_M_salt": "160", "v1_groups": ["G01"]}
    r = client.post(f"/c/{code}/steps/new", data=data)
    assert r.status_code == 400 and "at least two substances" in r.text


def test_substance_step_cannot_feed_a_chain(client):
    teacher(client)
    page = client.get("/c/demo-acid-base/steps/new?experiment=vinegar-acetic-acid").text
    assert "Result of step 1" in page and "Result of step 3" not in page


def test_substance_pages_in_german(client):
    client.get("/lang/de")
    teacher(client)
    cls = client.get("/c/demo-acid-base/s/3/class").text
    assert "Substanzen im Vergleich" in cls and "Abweichung vom Erwartungswert der Substanz" in cls
    form = client.get("/c/demo-acid-base/steps/new?experiment=hydrate-water&mode=substances").text
    assert "Verschiedene Substanzen" in form and "Molare Masse des wasserfreien Salzes" in form
