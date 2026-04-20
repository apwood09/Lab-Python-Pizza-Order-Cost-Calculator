def calculate_pizza_cost(): 
    print("--- Welcome to The Dough Delivery Calculator ---")

    # user inputs (size, distance, toppings)
    size = input("Enter pizza size (small/large): ").strip().lower()
    try: 
        toppings = int(input("Enter number of additional toppings: "))
        distance = float(input("Enter delivery distance in miles: "))
    except ValueError: 
        print("ERROR: please enter numbers for toppings & distance.")
        return 

    # base cost 
    if size == "small":
        base_cost = 8
    elif size == "large":
        base_cost = 12
    else:
        print("Invalid size. Restart and choose 'small' or 'large'.")

    # Topping Cost ($1/topping)
    topping_cost = toppings * 1

    # Delivery Fee ($2 first 5 miles & $1/mile after)
    if distance <= 5:
        delivery_fee = 2
    else :
        delivery_fee = 2 + (distance - 5) 

    # Total Cost 
    total_cost = base_cost + topping_cost + delivery_fee

    # Display Results 
    print("-" * 30)
    print(f"Your total order cost is: ${total_cost:.2f}")
    print("-" * 30)

if __name__ == "__main__":
    calculate_pizza_cost()