# Making dictionaries for all the items in the menu (categories wise).

dishes = {101:("Vegetable Noodles", 220.00),
               102:("Chicken Noodles", 160.00),
               103:("Vegetable Dumplings(10 pcs.)",120.00),
               104:("Chicken Dumplings(10 pcs.)",160.00),
               105:("Alfredo Sauce Pasta",190.00),
               106:("Spinach Sauce Pasta", 210.00)}

dessert = {201:("Chocolate Muffin", 99.00),
           202:("Croissant", 150.00),
           203:("Blueberry Cheesecake", 280.00),
           204:("Brownie", 120.00),
           205:("Tiramisu", 180.00)}

beverages = {301:("Espresso", 15.00),
             302:("Latte", 220.00),
             303:("Cappuccino", 190.00),
             304:("Hot chocolate", 180.00),
             305:("Ice tea",99.00)}

# Making a master dictionary, using dictionary unpacking method. Allowing a global lookup.

master_menu = {**dishes, **dessert, **beverages}

# Creating a mapping dictionary, assigning category codes to all the categories. For printing as well as referring.

menu = {1: "Dishes", 2: "Desserts", 3: "Beverages"}
category = {1: dishes, 2: dessert, 3: beverages}

# Defining a function to display category menu upon calling, instantly from category code.

def display_category(category_code):
    print(f"\n--- 📋 {menu[category_code]} ---")
    for code, (item, item_price) in category[category_code].items():
        print(f"Item Code: {code} | {item:<30} | ₹{item_price:.2f}")

# Defining a function to return the ordered items in form of a dictionary.

def order():
    customer_order = {}
    print("Welcome to Afifa's Café ~~!!")
    print("Please read the menu below and place your order. ( ˶ˆᗜˆ˵ )")
    
    for i in range(1, 4):
        display_category(i)
    
    while True:
        print("\n--- 🛒 Main Menu ---")
        print("1: Dishes | 2: Desserts | 3: Beverages | 'Done': Finish | 'Cancel': Remove Items")
        input_order = input("Selection: ").strip().lower()

        # Finalization of order.
        if input_order == "done":
            break
        
        # Handling Cancellation of items.

        elif input_order == "cancel":
            if not customer_order:
                print("\nYour cart is empty!")
                continue
            
            while True:
                cancel_item = input("\nEnter item code to cancel (or 'back'): ").strip().lower()
                if cancel_item == "back":
                    break
                
                try:
                    c_code = int(cancel_item)
                    if c_code in customer_order:
                        qty_to_remove = int(input(f"How many {master_menu[c_code][0]} to remove? "))
                        if qty_to_remove >= customer_order[c_code]:
                            del customer_order[c_code]
                            print("Item removed from cart.")
                        else:
                            customer_order[c_code] -= qty_to_remove
                            print(f"Updated {master_menu[c_code][0]} quantity.")
                    else:
                        print("That item is not in your cart.")
                except ValueError:
                    print("Invalid input. Please enter a numeric code.")

        # Handling item selections from different categories.
        elif input_order in ['1', '2', '3']:
            cat_choice = int(input_order)
            display_category(cat_choice)
            selected_cat = category[cat_choice]
            
            while True:
                item_choice = input("\nEnter item code (or 'back'): ").strip().lower()
                if item_choice == "back":
                    break
                
                try:
                    item_code = int(item_choice)
                    if item_code in selected_cat:
                        qty = int(input(f"Quantity of {selected_cat[item_code][0]}: "))
                        if qty > 0:
                            customer_order[item_code] = customer_order.get(item_code, 0) + qty
                        else:
                            print("Quantity must be at least 1.")
                    else:
                        print("Invalid item code for this category.")
                except ValueError:
                    print("Please enter a valid number.")
        else:
            print("\nInvalid selection. Use 1, 2, 3, 'Done', or 'Cancel'.")
            
    return customer_order

# Defining a funtion to return the bill given a ordered items dictionary.

def calculate_bill(order):
    if not order:
        print("\nYour order is empty. Hope to see you next time!")
        return
    
    print("\n\n--- 🧾 Your Final Bill ---")
    print(f"{'Item':<30} {'Qty':<10} {'Price':<12} {'Total':<10}")
    print("-" * 65)

    subtotal = 0
    for code, quantity in order.items():
        item_name, item_price = master_menu[code]
        item_cost = item_price * quantity
        subtotal += item_cost
        print(f"{item_name:<30} {quantity:<10} ₹{item_price:<11.2f} ₹{item_cost:<10.2f}")
    
    tax_rate = 0.05
    tax = subtotal * tax_rate
    total = subtotal + tax

    print("-" * 65)
    print(f"{'Subtotal:':<52} ₹{subtotal:.2f}")
    print(f"{'Tax (5%):':<52} ₹{tax:.2f}")
    print("=" * 65)
    print(f"{'TOTAL DUE:':<52} ₹{total:.2f}")
    print("=" * 65)
    print("Thank you for choosing Afifa's Café! Enjoy your meal. ( ˶ˆᗜˆ˵ )")

# Finally, calling the calculat_bill() function to generate a bill which takes order function as an argument. Which in turn runs to take input and returns customer_order dictionary to calculate_bill() function.

calculate_bill(order())