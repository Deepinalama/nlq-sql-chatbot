import os

import streamlit as st
from dotenv import load_dotenv

load_dotenv()


def get_config(key: str) -> str:
    try:
        if key in st.secrets:
            return st.secrets[key]
    except FileNotFoundError:
        pass
    value = os.getenv(key)
    if not value:
        st.error(f"Missing required config value: {key}")
        st.stop()
    return value


GROQ_API_KEY = get_config("GROQ_API_KEY")
DB_HOST = get_config("DB_HOST")
DB_PORT = get_config("DB_PORT")
DB_NAME = get_config("DB_NAME")
DB_USER = get_config("DB_USER")
DB_PASSWORD = get_config("DB_PASSWORD")