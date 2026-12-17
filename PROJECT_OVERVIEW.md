# Project overview

## Main database entities
- Product: product catalogue, prices, quantity and reorder threshold.
- StockMovement: audit trail for stock-in and stock-out operations.
- Sale: completed sales, quantities, unit prices and totals.

## Main routes
- `/` Dashboard
- `/products/` Product catalogue
- `/products/add/` Add product
- `/products/<id>/edit/` Edit product
- `/products/<id>/stock/` Record stock movement
- `/products/<id>/sell/` Record sale
- `/products/sales/` Sales history
- `/products/movements/` Stock movement history
- `/admin/` Django admin

## Important implementation details
- All application pages require login.
- Sales and stock adjustments use database transactions and row locking to avoid overselling.
- The database is configured for MySQL using environment variables loaded from `.env`.
- The included migration creates the inventory tables.
