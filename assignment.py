def read_amount(text):
    text = text.strip()
    if not text.isdigit():
        raise ValueError(“amount must be a whole number”)
    amount = int(text)
    if amount < 1 or amount > 5:
        raise ValueError(“amount must be from 1 to 5”)
    return amount


def sell(stock, item, amount):
    left = stock[item]
    if amount > left:
        raise ValueError(f”only {left} left”)
    stock[item] = left - amount


def handle_line(stock, line):
    if line.count(“:”) != 1:
        raise ValueError(“use the format ‘item: amount’”)
    item_part, amount_part = line.split(“:”)
    item = item_part.strip().lower()
    amount = read_amount(amount_part)
    sell(stock, item, amount)
    return (item, amount)


def main():
    stock = {“charger”: 4, “cable”: 3, “case”: 5, “headphones”: 2}
    sold = {}
    accepted = 0
    rejected = 0

    while True:
        sale = input(“Enter a sale: “)
        if sale.strip().lower() == “done”:
            break
        try:
            item, amount = handle_line(stock, sale)
            sold[item] = sold.get(item, 0) + amount
            accepted += 1
            print(f”{sale} -> sold”)
        except ValueError as error:
            rejected += 1
            print(f”{sale} -> {error}”)
        except KeyError as error:
            rejected += 1
            print(f”{sale} -> unknown item {error}”)

    print(f”Accepted sales: {accepted}”)
    print(f”Rejected sales: {rejected}”)

    if not sold:
        print(“Sold: none”)
    else:
        print(“Sold:”)
        for item, amount in sold.items():
            print(f”  {item}: {amount}”)
        best_item = “”
        best_amount = -1
        for item, amount in sold.items():
            if amount > best_amount:
                best_amount = amount
                best_item = item
        print(f”Best seller: {best_item} ({best_amount} pieces)”)

    out_of_stock = [item for item, left in stock.items() if left == 0]
    if out_of_stock:
        print(f”Out of stock: {‘, ‘.join(out_of_stock)}”)
    else:
        print(“Out of stock: none”)


if name == “__main__”:
    main()
