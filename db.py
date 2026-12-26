import sqlite3
from pathlib import Path


SCHEMA_PATH = Path(__file__).with_name("schema.sql")


def get_db(db_path):
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    return connection


def init_db(db_path):
    with get_db(db_path) as connection:
        connection.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
