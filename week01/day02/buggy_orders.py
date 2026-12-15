# week01/day02/buggy_orders.py — contains 2 hidden data bugs
orders = [
    {"id": 101, "item": "Mouse", "qty": 2, "unit_price": 25.0},
    {"id": 102, "item": "Keyboard", "qty": 1, "unit_price": 75.0},
    {
        "id": 103,
        "item": "Monitor",
        "qty": -1,
        "unit_price": 300.0,
    },  # Bug 1:negative qty
    {"id": 104, "item": "Cable", "qty": 3, "unit_price": 10.0},
    {"id": 105, "item": "Promo Gift", "qty": 0, "unit_price": 0.0},  # Bug 2:zero qty
]
total_revenue = 0.0
total_units = 0
# for order in orders:
#    line_total = order["qty"] * order["unit_price"]
#    total_revenue = total_revenue + line_total
#    total_units = total_units + order["qty"]
#    avg_price = total_revenue / total_units  # Watch this!

for order in orders:
    if order["qty"] <= 0:
        print(f"Skipping invalid order {order['id']} (qty={order['qty']})")
        continue
    line_total = order["qty"] * order["unit_price"]
    total_revenue = total_revenue + line_total
    total_units = total_units + order["qty"]
print(f"Final revenue: ${total_revenue:.2f} across {total_units} units.")
