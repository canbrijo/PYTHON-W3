def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying a discount if discount is >= 30%.
    
    :param price: Original price of the item (float)
    :param discount_percent: Discount percentage (float)
    :return: Final price after discount if applicable
    """
    if discount_percent >= 30:
        discount_amount = (discount_percent / 100) * price
        return price - discount_amount
    else:
        return price


# User  input
try:
    original_price = float(input("Enter the original price of the item: "))
    discount_percent = float(input("Enter the discount percentage: "))
# Calculate the final price
    final_price = calculate_discount(original_price, discount_percent)

# The result
    if discount_percent >= 30:
        print(f"The final price after a {discount_percent}% discount is: ${final_price:.2f}")
    else:
        print(f"No discount applied. Original price: ${original_price:.2f}")

except ValueError:
    print("Invalid input. Please enter numeric values for price and discount percentage.")
