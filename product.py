# product.py

def get_product_info(product_id, name, quantity, price):
    """
    Returns product information in a well-formatted string,
    including the total price.
    """
    total_price = quantity * price

    return (
        f"Product ID: {product_id}\n"
        f"Name: {name}\n"
        f"Quantity: {quantity}\n"
        f"Price: ₹{price:.2f}\n"
        f"Total Price: ₹{total_price:.2f}"
    )


if __name__ == "__main__":
    pid = input("Enter Product ID: ")
    pname = input("Enter Product Name: ")
    qty = int(input("Enter Quantity: "))
    pr = float(input("Enter Price: "))

    print("\n=== Product Information ===")
    print(get_product_info(pid, pname, qty, pr))