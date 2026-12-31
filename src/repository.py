"""All SQLite database operations are kept in this file."""

from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
import sqlite3

from .models import Product, PurchaseOrder, StockMovement, Supplier

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "inventory.db"
PO_STATUSES = ("Pending", "Approved", "Completed", "Cancelled")
MOVEMENT_TYPES = ("stock-in", "stock-out")


@dataclass(frozen=True)
class WriteResult:
    """Captures cursor metadata before the connection closes."""

    rowcount: int
    lastrowid: int | None


@contextmanager
def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    try:
        yield con
        con.commit()
    except Exception:
        con.rollback()
        raise
    finally:
        con.close()


def _query_all(sql, params=()):
    with get_connection() as con:
        cur = con.execute(sql, params)
        rows = cur.fetchall()
        cur.close()
        return rows


def _query_one(sql, params=()):
    with get_connection() as con:
        cur = con.execute(sql, params)
        row = cur.fetchone()
        cur.close()
        return row


def _execute_write(sql, params=()):
    with get_connection() as con:
        cur = con.execute(sql, params)
        result = WriteResult(rowcount=cur.rowcount, lastrowid=cur.lastrowid)
        cur.close()
        return result


def create_tables():
    with get_connection() as con:
        con.executescript(
            """
            CREATE TABLE IF NOT EXISTS suppliers (
                supplier_id TEXT PRIMARY KEY, name TEXT NOT NULL,
                phone TEXT NOT NULL, address TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS products (
                product_id TEXT PRIMARY KEY, name TEXT NOT NULL,
                quantity INTEGER NOT NULL CHECK(quantity >= 0),
                reorder_level INTEGER NOT NULL CHECK(reorder_level >= 0)
            );
            CREATE TABLE IF NOT EXISTS stock_movements (
                movement_id TEXT PRIMARY KEY, product_id TEXT NOT NULL,
                movement_type TEXT NOT NULL CHECK(movement_type IN ('stock-in', 'stock-out')),
                quantity INTEGER NOT NULL CHECK(quantity > 0),
                FOREIGN KEY(product_id) REFERENCES products(product_id) ON DELETE CASCADE
            );
            CREATE TABLE IF NOT EXISTS purchase_orders (
                order_id TEXT PRIMARY KEY, supplier_id TEXT NOT NULL, product_id TEXT NOT NULL,
                quantity INTEGER NOT NULL CHECK(quantity > 0),
                status TEXT NOT NULL DEFAULT 'Pending'
                    CHECK(status IN ('Pending', 'Approved', 'Completed', 'Cancelled')),
                FOREIGN KEY(supplier_id) REFERENCES suppliers(supplier_id),
                FOREIGN KEY(product_id) REFERENCES products(product_id)
            );
            """
        )


def _row_to_product(row):
    return Product(row["product_id"], row["name"], row["quantity"], row["reorder_level"])


def _row_to_supplier(row):
    return Supplier(row["supplier_id"], row["name"], row["phone"], row["address"])


def _row_to_movement(row):
    return StockMovement(row["movement_id"], row["product_id"], row["movement_type"], row["quantity"])


def _row_to_order(row):
    return PurchaseOrder(row["order_id"], row["supplier_id"], row["product_id"], row["quantity"], row["status"])


def _validate_stock_movement(product, movement):
    if product.product_id != movement.product_id:
        raise ValueError("Product ID mismatch.")
    if movement.movement_type not in MOVEMENT_TYPES:
        raise ValueError("Invalid movement type.")
    if movement.quantity <= 0:
        raise ValueError("Movement quantity must be positive.")
    if product.quantity < 0:
        raise ValueError("Product quantity cannot be negative.")


# Products
def add_product(product):
    result = _execute_write(
        "INSERT INTO products VALUES (?, ?, ?, ?)",
        (product.product_id, product.name, product.quantity, product.reorder_level),
    )
    return result.rowcount > 0


def get_product(product_id):
    row = _query_one("SELECT * FROM products WHERE product_id = ?", (product_id,))
    return _row_to_product(row) if row else None


def get_products():
    return [_row_to_product(r) for r in _query_all("SELECT * FROM products ORDER BY product_id")]


def update_product(product):
    result = _execute_write(
        "UPDATE products SET name=?, quantity=?, reorder_level=? WHERE product_id=?",
        (product.name, product.quantity, product.reorder_level, product.product_id),
    )
    return result.rowcount > 0


def delete_product(product_id):
    result = _execute_write("DELETE FROM products WHERE product_id = ?", (product_id,))
    return result.rowcount > 0


def get_low_stock():
    rows = _query_all("SELECT * FROM products WHERE quantity <= reorder_level ORDER BY quantity")
    return [_row_to_product(r) for r in rows]


# Suppliers
def add_supplier(supplier):
    result = _execute_write(
        "INSERT INTO suppliers VALUES (?, ?, ?, ?)",
        (supplier.supplier_id, supplier.name, supplier.phone, supplier.address),
    )
    return result.rowcount > 0


def get_supplier(supplier_id):
    row = _query_one("SELECT * FROM suppliers WHERE supplier_id = ?", (supplier_id,))
    return _row_to_supplier(row) if row else None


def get_suppliers():
    return [_row_to_supplier(r) for r in _query_all("SELECT * FROM suppliers ORDER BY supplier_id")]


def update_supplier(supplier):
    result = _execute_write(
        "UPDATE suppliers SET name=?, phone=?, address=? WHERE supplier_id=?",
        (supplier.name, supplier.phone, supplier.address, supplier.supplier_id),
    )
    return result.rowcount > 0


def delete_supplier(supplier_id):
    result = _execute_write("DELETE FROM suppliers WHERE supplier_id = ?", (supplier_id,))
    return result.rowcount > 0


# Stock movements
def save_stock_movement(product, movement):
    _validate_stock_movement(product, movement)
    with get_connection() as con:
        cur = con.execute("SELECT 1 FROM products WHERE product_id = ?", (movement.product_id,))
        exists = cur.fetchone() is not None
        cur.close()
        if not exists:
            raise ValueError("Product not found.")

        update_cur = con.execute(
            "UPDATE products SET quantity=? WHERE product_id=?",
            (product.quantity, product.product_id),
        )
        updated_rows = update_cur.rowcount
        update_cur.close()
        if updated_rows == 0:
            raise ValueError("Product not found.")

        insert_cur = con.execute(
            "INSERT INTO stock_movements VALUES (?, ?, ?, ?)",
            (movement.movement_id, movement.product_id, movement.movement_type, movement.quantity),
        )
        inserted_rows = insert_cur.rowcount
        insert_cur.close()
    return inserted_rows > 0


def get_stock_movements():
    return [_row_to_movement(r) for r in _query_all("SELECT * FROM stock_movements ORDER BY movement_id")]


# Purchase orders
def add_purchase_order(order):
    result = _execute_write(
        "INSERT INTO purchase_orders VALUES (?, ?, ?, ?, ?)",
        (order.order_id, order.supplier_id, order.product_id, order.quantity, order.status),
    )
    return result.rowcount > 0


def get_purchase_order(order_id):
    row = _query_one("SELECT * FROM purchase_orders WHERE order_id = ?", (order_id,))
    return _row_to_order(row) if row else None


def get_purchase_orders():
    return [_row_to_order(r) for r in _query_all("SELECT * FROM purchase_orders ORDER BY order_id")]


def update_purchase_order_status(order_id, status):
    if status not in PO_STATUSES:
        raise ValueError("Invalid purchase order status.")
    result = _execute_write(
        "UPDATE purchase_orders SET status=? WHERE order_id=?",
        (status, order_id),
    )
    return result.rowcount > 0


def delete_purchase_order(order_id):
    result = _execute_write("DELETE FROM purchase_orders WHERE order_id = ?", (order_id,))
    return result.rowcount > 0