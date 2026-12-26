# System Design

## Application flow
User -> CLI menu (`main.py`) -> Business rules (`services.py`) -> SQLite access (`repository.py`) -> `data/inventory.db`.

## Database tables
- `suppliers`: supplier_id, name, phone, email
- `products`: product_id, name, price, quantity, minimum_stock, supplier_id
- `stock_movements`: movement_id, product_id, movement_type, quantity, note, created_at

## Main rule
Stock-out is accepted only when the requested quantity is not greater than available stock.
