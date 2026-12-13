import pandas as pd
import psycopg2
import streamlit as st

from nlq_chatbot.config.settings import (
    DB_HOST,
    DB_NAME,
    DB_PASSWORD,
    DB_PORT,
    DB_USER,
)


@st.cache_resource
def connect_to_live_database():
    """Establishes a connection to the PostgreSQL instance (e.g. Neon)."""
    return psycopg2.connect(
        host=DB_HOST,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        port=DB_PORT,
        sslmode="require",
    )


def get_db_connection():
    """Returns a live DB connection, transparently reconnecting if the
    cached one has died (e.g. Neon auto-suspended it after inactivity)."""
    conn = connect_to_live_database()
    try:
        if conn.closed != 0:
            raise psycopg2.OperationalError("cached connection is closed")
        cur = conn.cursor()
        cur.execute("SELECT 1")
        cur.close()
    except (psycopg2.OperationalError, psycopg2.InterfaceError):
        connect_to_live_database.clear()
        conn = connect_to_live_database()
    return conn


def run_query(sql: str) -> pd.DataFrame:
    return pd.read_sql_query(sql, get_db_connection())