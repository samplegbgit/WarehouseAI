def inventory_report(data):

    total_value = 0

    print("\n--- Warehouse Report ---\n")

    for product, stock, price in data:

        stock = int(stock)
        price = float(price)

        value = stock * price
        total_value += value

        print(f"{product}: {stock} units")

        if stock < 10:
            print("Low Stock Alert")

    print("\nTotal Inventory Value: ₹", round(total_value, 2))