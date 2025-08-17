def calculate_discount(price, discount_percent):
    """
    Calculates the final price after applying a discount.
    
    The discount is only applied if the discount percentage is 20% or higher.
    
    Args:
        price (float): The original price of the item.
        discount_percent (float): The discount percentage to be applied.
        
    Returns:
        float: The final price after the discount, or the original price if no
               discount was applied.
    """
    if discount_percent >= 20:
        # Calculate the discount amount
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        # Return the original price if the discount is less than 20%
        return price

# --- Main program to get user input and print the result ---

if __name__ == "__main__":
    try:
        # Prompt the user for the original price
        original_price_str = input("Enter the original price of the item: ")
        original_price = float(original_price_str)
        
        # Prompt the user for the discount percentage
        discount_percent_str = input("Enter the discount percentage: ")
        discount_percent = float(discount_percent_str)
        
        # Call the function to get the final price
        final_price = calculate_discount(original_price, discount_percent)
        
        # Check if a discount was applied and print the result
        if final_price < original_price:
            print(f"A discount of {discount_percent:.2f}% was applied.")
            print(f"The final price is: ${final_price:.2f}")
        else:
            print("No discount was applied because the percentage was less than 20%.")
            print(f"The original price remains: ${original_price:.2f}")
            
    except ValueError:
        # Handle cases where the user enters non-numeric input
        print("Invalid input. Please enter valid numbers for price and discount.")

