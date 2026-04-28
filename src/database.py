import sqlite3
from pathlib import Path
from typing import Any


DEFAULT_DB_PATH = Path("data/yarismalar.db")
DEFAULT_TABLE_NAME = "Rotalar"


def get_connection(db_path: Path = DEFAULT_DB_PATH) -> sqlite3.Connection:
    if not db_path.exists():
        raise FileNotFoundError(f"Veritabanı dosyası bulunamadı: {db_path}")

    return sqlite3.connect(db_path)


def list_tables(db_path: Path = DEFAULT_DB_PATH) -> list[str]:
    conn = get_connection(db_path)
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name;")
        rows = cursor.fetchall()
        return [row[0] for row in rows]
    finally:
        conn.close()


def get_table_columns(
    table_name: str = DEFAULT_TABLE_NAME,
    db_path: Path = DEFAULT_DB_PATH,
) -> list[str]:
    conn = get_connection(db_path)
    try:
        cursor = conn.cursor()
        cursor.execute(f"PRAGMA table_info({table_name});")
        rows = cursor.fetchall()
        return [row[1] for row in rows]
    finally:
        conn.close()


def count_rows(
    table_name: str = DEFAULT_TABLE_NAME,
    db_path: Path = DEFAULT_DB_PATH,
) -> int:
    conn = get_connection(db_path)
    try:
        cursor = conn.cursor()
        cursor.execute(f"SELECT COUNT(*) FROM {table_name};")
        return int(cursor.fetchone()[0])
    finally:
        conn.close()


def fetch_sample_rows(
    table_name: str = DEFAULT_TABLE_NAME,
    db_path: Path = DEFAULT_DB_PATH,
    limit: int = 5,
) -> list[dict[str, Any]]:
    conn = get_connection(db_path)
    conn.row_factory = sqlite3.Row

    try:
        cursor = conn.cursor()
        cursor.execute(f"SELECT * FROM {table_name} LIMIT ?;", (limit,))
        rows = cursor.fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()


def fetch_route_rows(
    table_name: str = DEFAULT_TABLE_NAME,
    db_path: Path = DEFAULT_DB_PATH,
) -> list[dict[str, Any]]:
    conn = get_connection(db_path)
    conn.row_factory = sqlite3.Row

    try:
        cursor = conn.cursor()
        cursor.execute(
            f"""
            SELECT Id, TakimNo, Enlem, Boylam, Irtifa, Zaman
            FROM {table_name}
            ORDER BY Zaman ASC, Id ASC;
            """
        )
        rows = cursor.fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()
