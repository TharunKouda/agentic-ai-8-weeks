"""Week 1 tools — implement these yourself first, then wire them to the agent.

Sample DB: create data_helper.db with sqlite3, tables:
  customers(id, name, city)
  orders(id, customer_id, product, quantity, amount)
Seed ~10 rows each so SQL answers are checkable by hand.
"""
import ast
import operator
import sqlite3

DB_PATH = "data_helper.db"

_OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
        ast.Div: operator.truediv, ast.USub: operator.neg}


def calculate(expression: str) -> str:
    """Safely evaluate an arithmetic expression, e.g. '1247 * 38'."""
    def _eval(node):
        if isinstance(node, ast.Expression):
            return _eval(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in _OPS:
            return _OPS[type(node.op)](_eval(node.left), _eval(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in _OPS:
            return _OPS[type(node.op)](_eval(node.operand))
        raise ValueError(f"Unsupported expression: {expression}")
    return str(_eval(ast.parse(expression, mode="eval")))


def get_schema(table: str) -> str:
    """Return columns/types for a table. TODO: PRAGMA table_info, validate table name."""
    raise NotImplementedError


def run_sql(query: str) -> str:
    """Run a read-only SELECT and return rows as text.
    TODO: reject anything that isn't a single SELECT; cap rows returned."""
    raise NotImplementedError


TOOLS = {"calculate": calculate, "get_schema": get_schema, "run_sql": run_sql}
