"""All SQLite database operations are kept in this file."""

import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
DB_PATH = DATA_DIR / "inventory.db"


def get_connection():
    DATA_DIR.mkdir(exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def create_tables():
    with get_connection() as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS suppliers (
                supplier_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                phone TEXT,
                email TEXT
            )
        """)
        con.execute("""
            CREATE TABLE IF NOT EXISTS products (
                product_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                price REAL NOT NULL CHECK(price >= 0),
                quantity INTEGER NOT NULL DEFAULT 0 CHECK(quantity >= 0),
                minimum_stock INTEGER NOT NULL DEFAULT 5 CHECK(minimum_stock >= 0),
                supplier_id INTEGER,
                FOREIGN KEY (supplier_id) REFERENCES suppliers(supplier_id)
                    ON DELETE SET NULL
            )
        """)
        con.execute("""
            CREATE TABLE IF NOT EXISTS stock_movements (
                movement_id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_id INTEGER NOT NULL,
                movement_type TEXT NOT NULL CHECK(movement_type IN ('IN', 'OUT')),
                quantity INTEGER NOT NULL CHECK(quantity > 0),
                note TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (product_id) REFERENCES products(product_id)
                    ON DELETE CASCADE
            )
        """)


def add_supplier(name, phone, email):
    with get_connection() as con:
        cur = con.execute(
            "INSERT INTO suppliers(name, phone, email) VALUES (?, ?, ?)",
            (name, phone, email)
        )
        return cur.lastrowid


def get_suppliers():
    with get_connection() as con:
        return con.execute("SELECT * FROM suppliers ORDER BY supplier_id").fetchall()


def add_product(name, price, quantity, minimum_stock, supplier_id=None):
    with get_connection() as con:
        cur = con.execute("""
            INSERT INTO products(name, price, quantity, minimum_stock, supplier_id)
            VALUES (?, ?, ?, ?, ?)
        """, (name, price, quantity, minimum_stock, supplier_id))
        product_id = cur.lastrowid
        if quantity > 0:
            con.execute("""
                INSERT INTO stock_movements(product_id, movement_type, quantity, note)
                VALUES (?, 'IN', ?, 'Opening stock')
            """, (product_id, quantity))
        return product_id


def get_products():
    with get_connection() as con:
        return con.execute("""
            SELECT p.*, s.name AS supplier_name
            FROM products p
            LEFT JOIN suppliers s ON p.supplier_id = s.supplier_id
            ORDER BY p.product_id
        """).fetchall()


def get_product(product_id):
    with get_connection() as con:
        return con.execute(
            "SELECT * FROM products WHERE product_id = ?", (product_id,)
        ).fetchone()


def update_product(product_id, name, price, minimum_stock, supplier_id):
    with get_connection() as con:
        cur = con.execute("""
            UPDATE products
            SET name = ?, price = ?, minimum_stock = ?, supplier_id = ?
            WHERE product_id = ?
        """, (name, price, minimum_stock, supplier_id, product_id))
        return cur.rowcount > 0


def delete_product(product_id):
    with get_connection() as con:
        cur = con.execute("DELETE FROM products WHERE product_id = ?", (product_id,))
        return cur.rowcount > 0


def change_stock(product_id, movement_type, quantity, note=""):
    with get_connection() as con:
        product = con.execute(
            "SELECT quantity FROM products WHERE product_id = ?", (product_id,)
        ).fetchone()
        if product is None:
            return False, "Product not found."
        current = product["quantity"]
        if movement_type == "OUT" and quantity > current:
            return False, "Not enough stock available."
        new_quantity = current + quantity if movement_type == "IN" else current - quantity
        con.execute(
            "UPDATE products SET quantity = ? WHERE product_id = ?",
            (new_quantity, product_id)
        )
        con.execute("""
            INSERT INTO stock_movements(product_id, movement_type, quantity, note)
            VALUES (?, ?, ?, ?)
        """, (product_id, movement_type, quantity, note))
        return True, f"Stock updated. New quantity: {new_quantity}"


def get_low_stock():
    with get_connection() as con:
        return con.execute("""
            SELECT * FROM products
            WHERE quantity <= minimum_stock
            ORDER BY quantity
        """).fetchall()


def get_stock_movements():
    with get_connection() as con:
        return con.execute("""
            SELECT m.*, p.name AS product_name
            FROM stock_movements m
            JOIN products p ON m.product_id = p.product_id
            ORDER BY m.movement_id DESC
        """).fetchall()


def seed_sample_data():
    """Add fictional sample records only when the database is empty."""
    with get_connection() as con:
        count = con.execute("SELECT COUNT(*) FROM products").fetchone()[0]
        if count:
            return
    supplier_id = add_supplier("Demo Electronics Supplier", "9000000001",
                               "supplier@example.test")
    add_product("Wireless Mouse", 450.00, 20, 5, supplier_id)
    add_product("USB Keyboard", 650.00, 3, 8, supplier_id)
    add_product("HDMI Cable", 250.00, 12, 4, supplier_id)
