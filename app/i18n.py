"""Two interface languages, English and German.

English text is the key: `_("Enter values")` returns the German text when the
current request is in German, and the English text otherwise. Text with values
uses named placeholders: `_("Run {i}", i=2)`. Anything without a German entry
(for example an experiment someone wrote in the builder) is shown as written.

The language of a request comes from the `lang` cookie, set when a visitor
clicks DE or EN; without the cookie the browser's Accept-Language decides.
"""
from contextvars import ContextVar

from .i18n_de import DE

LANGS = ("en", "de")
DEFAULT = "en"
COOKIE = "lang"
_current: ContextVar[str] = ContextVar("lang", default=DEFAULT)


def lang() -> str:
    return _current.get()


def set_lang(code: str):
    return _current.set(code if code in LANGS else DEFAULT)


def _(text: str, **values) -> str:
    if not text:
        return text
    out = DE.get(text, text) if _current.get() == "de" else text
    return out.format(**values) if values else out


def _n(singular: str, plural: str, n: int, **values) -> str:
    """Singular or plural form; `n` is available as a placeholder."""
    return _(singular if n == 1 else plural, n=n, **values)


def num(value: float, decimals: int, signed: bool = False) -> str:
    """A number with a fixed number of decimals and the decimal mark of the language."""
    if round(value, decimals) == 0:
        value = 0.0                     # no "-0.0"
    text = f"{value:{'+' if signed else ''}.{decimals}f}"
    return text.replace(".", ",") if _current.get() == "de" else text


def g(value: float) -> str:
    """Shortest form of a number (like %g) with the decimal mark of the language."""
    text = f"{value:g}"
    return text.replace(".", ",") if _current.get() == "de" else text


def in_sentence(label: str) -> str:
    """A label used inside a sentence. English lower-cases the first letter (but keeps
    acronyms like KHP); German keeps capitals, since nouns are capitalised."""
    if _current.get() == "de":
        return label
    return label[:1].lower() + label[1:] if len(label) > 1 and label[1].islower() else label


def detect(cookie_header: str, accept_language: str) -> str:
    """Language from the cookie, otherwise from the browser's preferred languages."""
    for part in cookie_header.split(";"):
        name, _sep, value = part.strip().partition("=")
        if name == COOKIE and value in LANGS:
            return value
    for item in accept_language.split(","):
        code = item.split(";")[0].strip().lower()[:2]
        if code in LANGS:
            return code
    return DEFAULT


class LanguageMiddleware:
    """Sets the language for the whole request (pure ASGI, so the value reaches
    endpoints and templates)."""

    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)
        headers = {k.decode("latin-1").lower(): v.decode("latin-1") for k, v in scope["headers"]}
        token = set_lang(detect(headers.get("cookie", ""), headers.get("accept-language", "")))
        try:
            await self.app(scope, receive, send)
        finally:
            _current.reset(token)
