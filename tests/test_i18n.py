"""German and English: switching, detection, number format and complete translations."""
import re

import pytest
from fastapi.testclient import TestClient

from app import i18n
from app.experiments import BUILTINS
from app.i18n_de import DE
from scripts.i18n_keys import all_keys

PLACEHOLDER = re.compile(r"\{(\w*)\}")
TYPO_RUNS = {"m_KHP_1": "0.4100", "V_start_1": "0.20", "V_end_1": "20.54",
             "m_KHP_2": "0.4200", "V_start_2": "0.40", "V_end_2": "22.14",
             "m_KHP_3": "0.4150", "V_start_3": "0.10", "V_end_3": "20.69"}


@pytest.fixture()
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("LAB_DB", str(tmp_path / "test.db"))
    from app.main import app
    with TestClient(app) as c:
        yield c


def test_every_text_has_a_german_translation():
    assert sorted(all_keys() - set(DE)) == []


def test_translations_keep_their_placeholders():
    for en, de in DE.items():
        assert sorted(PLACEHOLDER.findall(en)) == sorted(PLACEHOLDER.findall(de)), en


def test_detect_prefers_cookie_then_browser_language():
    assert i18n.detect("lang=en", "de-DE,de;q=0.9") == "en"
    assert i18n.detect("", "de-DE,de;q=0.9,en;q=0.8") == "de"
    assert i18n.detect("other=1", "fr-FR,en;q=0.5") == "en"
    assert i18n.detect("lang=xx", "") == "en"


def test_numbers_use_the_decimal_mark_of_the_language():
    token = i18n.set_lang("de")
    try:
        assert i18n.num(0.98694, 4) == "0,9869"
        assert i18n.num(-1.25, 1, signed=True) == "-1,2"
        assert i18n.g(22.41) == "22,41"
        assert i18n.in_sentence("Masse des Tiegels") == "Masse des Tiegels"
    finally:
        i18n._current.reset(token)
    assert i18n.num(0.98694, 4) == "0.9869"
    assert i18n.in_sentence("Mass of KHP") == "mass of KHP"


def test_switch_sets_cookie_and_returns_to_page(client):
    r = client.get("/lang/de?next=/e/naoh-titer", follow_redirects=False)
    assert r.status_code == 303 and r.headers["location"] == "/e/naoh-titer"
    assert "lang=de" in r.headers["set-cookie"]
    page = client.get("/e/naoh-titer")
    assert '<html lang="de">' in page.text
    assert "Titerbestimmung von 0,1 mol/L Natronlauge" in page.text
    assert "Durchführung" in page.text
    client.get("/lang/en")
    assert "Titer of 0.1 mol/L sodium hydroxide" in client.get("/e/naoh-titer").text


def test_switch_never_redirects_to_another_site(client):
    r = client.get("/lang/de?next=//evil.example", follow_redirects=False)
    assert r.headers["location"] == "/"
    assert client.get("/lang/fr", follow_redirects=False).status_code == 404


def test_browser_language_decides_without_cookie(client):
    r = client.get("/", headers={"Accept-Language": "de-DE,de;q=0.9"})
    assert "Laborprotokolle, direkt am Platz geprüft" in r.text
    for exp in BUILTINS:
        assert DE[exp.title] in r.text


def test_german_pages_render(client):
    client.get("/lang/de")
    for path in ["/", "/about", "/courses", "/courses/new", "/experiments/new",
                 "/experiments/new?template=gravimetry", "/experiments/new?source=hydrate-water",
                 "/e/vinegar-acetic-acid/class", "/e/molar-volume-h2/stations", "/s/1"]:
        r = client.get(path)
        assert r.status_code == 200, path
        assert '<html lang="de">' in r.text, path


def test_german_findings_with_decimal_comma(client):
    client.get("/lang/de")
    r = client.post("/e/naoh-titer/new", data={"group_code": "G31", "station": "2", **TYPO_RUNS})
    assert r.status_code == 200
    assert "Möglicher Tippfehler" in r.text
    assert "22,14 mL könnte ein Tippfehler für 21,24 mL sein" in r.text
    assert "Ihr Ergebnis im Vergleich zum Kurs" in r.text
    assert "Kursmedian" in r.text


def test_german_entry_errors(client):
    client.get("/lang/de")
    form = {"group_code": "G32", "station": "2", **TYPO_RUNS, "V_end_1": "0.10"}
    r = client.post("/e/naoh-titer/new", data=form)
    assert r.status_code == 400
    assert "Messung 1: Bürettenstand am Ende muss größer sein als Bürettenstand am Anfang." in r.text


def test_german_course_pages(client):
    client.get("/lang/de")
    client.post("/courses/join", data={"code": "demo-acid-base", "password": "demo-teacher"})
    r = client.get("/c/demo-acid-base")
    assert "Demokurs: Säure-Base-Kette" in r.text
    assert "Angemeldet als" in r.text and "Kursleitung" in r.text
    step = client.get("/c/demo-acid-base/s/2/new")
    assert "Aus früheren Schritten übernommen" in step.text
