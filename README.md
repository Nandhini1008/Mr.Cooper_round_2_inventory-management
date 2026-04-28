# Inventory Management System

## Problem Statement

This project is a simple inventory management simulation for tracking product stock, suppliers, purchase orders, and goods received. It demonstrates how inventory updates trigger supplier purchase orders and how goods received are recorded after stock updates.

## Approach / Logic Used

- `product.py`
  - Defines a `Product` class with SKU, name, category, unit quantity, reorder level, current stock list, and supplier ID.
  - `updateStock()` checks whether the product exists in the product catalog.
  - If the product is valid, it appends a new stock entry to `currentStock` and creates a purchase order through the `Supplier` class.
  - `isLowStock()` and `getStockHistory()` are placeholders for future stock-level and history functionality.

- `supplier.py`
  - Defines a `Supplier` class that receives product entries.
  - `createPO()` generates a new purchase order ID, appends it to the product data, and creates a `Purchase_Order` object.
  - The purchase order is then automatically approved.

- `purchase_order.py`
  - Defines a `Purchase_Order` class with a default status of `Consideration`.
  - `approve()` marks the order as approved and records an approval date.

- `goods_received.py`
  - Defines a `Goods_received` class for recording goods received items together with a GRN ID.
  - `record()` appends the GRN ID to the received item record and prints the result.

- `main.py`
  - Creates a sample `Product` instance and updates its stock.
  - If the stock update adds a new item, a `Goods_received` record is created and logged.

## How to Run

1. Open a terminal and navigate to the project root folder:

   ```powershell
   cd X:\Inventory_Management_System
   ```

2. Run the main script with Python:

   ```powershell
   python main.py
   ```

3. Observe the console output for stock update logs, purchase order creation, approval, and goods received recording.

## Notes

- This project currently uses in-memory lists and prints output directly to the console.
- The code can be extended to add stock history, low-stock alerts, persistent storage, and supplier delivery tracking.
