def calculate_discount(price, discount_percent):
    """Function calculate discount"""

    #  Convert percentage to decimal 
    discount_decimal = discount_percent / 100

    if discount_percent >= 0.2:
        discount_amount = price * discount_decimal
        final_price = price - discount_amount
        return final_price
    else:
        return price


# ----Make usse of the function ----

# Enter original price
original_price = float(input("Enter price: "))

# Enter discount percentage
discount_percentage = float(input("Enter percentage: "))

final_price = calculate_discount(original_price, discount_percentage)

if discount_percentage >= 20:
    print(f"Final price after {discount_percentage}% discount: ${final_price}")
else:
    print(f"No discount! Original price: ${original_price}")
# End-of-file (EOF)