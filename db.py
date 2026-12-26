import sqlite3
from pathlib import Path

from flask import g


SCHEMA_PATH = Path(__file__).with_name("schema.sql")


def turkish_casefold(value):
    if value is None:
        return None
    translations = str.maketrans({
        "I": "i",
        "İ": "i",
        "ı": "i",
    })
    return value.translate(translations).casefold()


def get_db(db_path):
    if "db" not in g:
        connection = sqlite3.connect(db_path)
        connection.row_factory = sqlite3.Row
        connection.create_function("turk_casefold", 1, turkish_casefold)
        g.db = connection
    return g.db


def close_db(_error=None):
    connection = g.pop("db", None)
    if connection is not None:
        connection.close()


def init_db(db_path):
    connection = sqlite3.connect(db_path)
    try:
        connection.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
        connection.commit()
    finally:
        connection.close()
