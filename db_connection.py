"""Database connection, initialization, and query helpers for AI Tracker DB."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any, Optional, Sequence, Tuple

import mysql.connector
from mysql.connector import Error, IntegrityError, errorcode
import pandas as pd
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
ENV_PATH = BASE_DIR / ".env"
SCHEMA_PATH = BASE_DIR / "schema.sql"

REQUIRED_TABLES = (
    "Engineers",
    "Datasets",
    "Data_Labels",
    "AI_Models",
    "Training_Runs",
    "Model_Evaluations",
)

# Load environment variables from .env in the project root
load_dotenv(dotenv_path=ENV_PATH)


def _get_db_config(include_database: bool = True) -> dict[str, Any]:
    """Build MySQL connection configuration dictionary from environment variables."""
    load_dotenv(dotenv_path=ENV_PATH)
    config: dict[str, Any] = {
        "host": os.getenv("DB_HOST", "localhost"),
        "port": int(os.getenv("DB_PORT", "3306")),
        "user": os.getenv("DB_USER", "root"),
        "password": os.getenv("DB_PASSWORD", ""),
    }
    if include_database:
        config["database"] = os.getenv("DB_NAME", "ai_tracker_db")
        config["autocommit"] = False
    return config


def get_server_connection() -> mysql.connector.MySQLConnection:
    """Connect to the MySQL server without selecting a specific database."""
    return mysql.connector.connect(**_get_db_config(include_database=False))


def get_db_connection() -> mysql.connector.MySQLConnection:
    """Connect directly to DB_NAME with autocommit disabled."""
    return mysql.connector.connect(**_get_db_config(include_database=True))


def _format_connection_error(err: Error) -> str:
    """Convert low-level MySQL connection errors into user-friendly messages."""
    if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
        return (
            "MySQL authentication failed. Please check DB_USER and DB_PASSWORD "
            "in your .env file."
        )
    if err.errno in (errorcode.CR_CONN_HOST_ERROR, errorcode.CR_CONNECTION_ERROR, 2003):
        return (
            "Could not connect to the MySQL server. Make sure the MySQL service "
            "is running and DB_HOST / DB_PORT are correct."
        )
    if err.errno == errorcode.ER_BAD_DB_ERROR:
        return f"Target database does not exist yet: {err.msg}"
    if err.errno == 3819:
        return f"Domain CHECK constraint violated (value out of valid range): {err.msg}"
    if err.errno == 1264:
        return f"Numeric or enum value out of allowed column range: {err.msg}"
    return f"MySQL error ({err.errno}): {err.msg}"


def _format_integrity_error(err: IntegrityError) -> str:
    """Convert IntegrityError codes into clear messages for UI feedback."""
    if err.errno == errorcode.ER_DUP_ENTRY:
        return f"Duplicate entry violates a unique constraint: {err.msg}"
    if err.errno == errorcode.ER_ROW_IS_REFERENCED_2:
        return (
            "Cannot delete or modify this record because it is referenced by "
            "existing datasets or training runs (Foreign Key restriction)."
        )
    if err.errno == errorcode.ER_NO_REFERENCED_ROW_2:
        return (
            "Referenced parent record does not exist. Please select a valid "
            "Engineer, Dataset, Model, or Training Run."
        )
    return f"Database integrity constraint violated: {err.msg}"


def _split_sql_statements(sql_text: str) -> list[str]:
    """Strip '--' comment lines and split SQL statements by ';' outside quoted strings."""
    cleaned_lines = [
        line for line in sql_text.splitlines() if not line.lstrip().startswith("--")
    ]
    cleaned_sql = "\n".join(cleaned_lines)

    statements: list[str] = []
    current: list[str] = []
    in_single_quote = False
    in_double_quote = False
    i = 0
    length = len(cleaned_sql)

    while i < length:
        ch = cleaned_sql[i]

        if ch == "\\" and (in_single_quote or in_double_quote) and i + 1 < length:
            current.append(ch)
            current.append(cleaned_sql[i + 1])
            i += 2
            continue

        if ch == "'" and not in_double_quote:
            # Handle SQL escaped single quote ('') inside single-quoted literal
            if in_single_quote and i + 1 < length and cleaned_sql[i + 1] == "'":
                current.append("''")
                i += 2
                continue
            in_single_quote = not in_single_quote
            current.append(ch)
        elif ch == '"' and not in_single_quote:
            in_double_quote = not in_double_quote
            current.append(ch)
        elif ch == ";" and not in_single_quote and not in_double_quote:
            stmt = "".join(current).strip()
            if stmt:
                statements.append(stmt)
            current = []
        else:
            current.append(ch)

        i += 1

    trailing = "".join(current).strip()
    if trailing:
        statements.append(trailing)

    return statements


def initialize_database(force_reset: bool = False) -> Tuple[bool, str]:
    """Ensure DB_NAME exists with all 6 tables, running schema.sql when needed."""
    load_dotenv(dotenv_path=ENV_PATH)
    db_name = os.getenv("DB_NAME", "ai_tracker_db")
    conn: Optional[mysql.connector.MySQLConnection] = None
    cursor = None

    try:
        conn = get_server_connection()
        conn.autocommit = False
        cursor = conn.cursor()

        # Check whether the database exists and already has all 6 required tables
        if not force_reset:
            cursor.execute(
                """
                SELECT TABLE_NAME
                FROM INFORMATION_SCHEMA.TABLES
                WHERE TABLE_SCHEMA = %s
                """,
                (db_name,),
            )
            existing_tables = {row[0].lower() for row in cursor.fetchall()}
            required_lower = {tbl.lower() for tbl in REQUIRED_TABLES}
            if required_lower.issubset(existing_tables):
                return True, "Database ready"

        if not SCHEMA_PATH.exists():
            return False, f"Schema file not found at {SCHEMA_PATH}"

        sql_text = SCHEMA_PATH.read_text(encoding="utf-8")
        statements = _split_sql_statements(sql_text)

        for stmt in statements:
            cursor.execute(stmt)

        conn.commit()
        return True, "Database ready"

    except Error as err:
        if conn is not None:
            try:
                conn.rollback()
            except Error:
                pass
        return False, _format_connection_error(err)
    except OSError as err:
        return False, f"Failed to read schema.sql: {err}"
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def fetch_dataframe(
    query: str, params: Optional[Sequence[Any]] = None
) -> pd.DataFrame:
    """Execute a parameterized SELECT query and return results as a DataFrame."""
    conn: Optional[mysql.connector.MySQLConnection] = None
    cursor = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(query, tuple(params) if params is not None else ())
        rows = cursor.fetchall()
        columns = [col[0] for col in cursor.description] if cursor.description else []
        return pd.DataFrame(rows, columns=columns)
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def execute_write(
    query: str, params: Optional[Sequence[Any]] = None
) -> Tuple[bool, str]:
    """Execute a parameterized INSERT/UPDATE/DELETE statement safely."""
    conn: Optional[mysql.connector.MySQLConnection] = None
    cursor = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(query, tuple(params) if params is not None else ())
        conn.commit()
        return True, "Success"
    except IntegrityError as err:
        if conn is not None:
            try:
                conn.rollback()
            except Error:
                pass
        return False, _format_integrity_error(err)
    except Error as err:
        if conn is not None:
            try:
                conn.rollback()
            except Error:
                pass
        return False, _format_connection_error(err)
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()
