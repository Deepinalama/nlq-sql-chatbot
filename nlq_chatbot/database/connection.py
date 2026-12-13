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