# test_product.py

from product import get_product_info

def test_get_product_info():
    expected_output = (
        "Product ID: P101\n"
        "Name: Mouse\n"
        "Quantity: 5\n"
        "Price: ₹150.00\n"
        "Total Price: ₹750.00"
    )

    result = get_product_info("P101", "Mouse", 5, 150.0)
    assert result == expected_output