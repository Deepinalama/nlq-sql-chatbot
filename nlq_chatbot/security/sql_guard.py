import re

FORBIDDEN_KEYWORDS = [
    "DROP", "DELETE", "UPDATE", "INSERT", "ALTER", "TRUNCATE",
    "CREATE", "GRANT", "REVOKE", "EXEC", "EXECUTE", "MERGE",
    "REPLACE", "ATTACH", "DETACH", "COPY", "CALL", "DO",
]


def is_safe_select(sql: str) -> bool:
    """Returns True only if the query is a single, read-only SELECT statement."""
    cleaned = sql.strip().rstrip(";")

    if not re.match(r"^\s*(WITH\b.*?\bSELECT|SELECT)\b", cleaned, re.IGNORECASE | re.DOTALL):
        return False

    if ";" in cleaned:
        return False

    upper_sql = cleaned.upper()
    for word in FORBIDDEN_KEYWORDS:
        if re.search(rf"\b{word}\b", upper_sql):
            return False

    return True