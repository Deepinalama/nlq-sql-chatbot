import pytest

from nlq_chatbot.security.sql_guard import is_safe_select


def test_allows_simple_select():
    assert is_safe_select("SELECT * FROM products;") is True


def test_allows_cte_select():
    sql = "WITH t AS (SELECT 1 AS x) SELECT x FROM t"
    assert is_safe_select(sql) is True


def test_allows_column_names_that_contain_keywords():
    assert is_safe_select("SELECT created_at FROM orders") is True


@pytest.mark.parametrize("bad_sql", [
    "DROP TABLE orders",
    "UPDATE products SET stock = 0",
    "DELETE FROM orders",
    "SELECT 1; DROP TABLE orders",
    "INSERT INTO orders VALUES (1)",
])
def test_blocks_unsafe_queries(bad_sql):
    assert is_safe_select(bad_sql) is False