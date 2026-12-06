"""The launcher's texts, from strings.json. English only for now; the file keeps one table per language so others
can be added later."""
from . import data

LANGUAGE = "en"


def t(key: str, *args) -> str:
    text = data.load("strings.json")[LANGUAGE].get(key, key)
    return text.format(*args) if args else text
