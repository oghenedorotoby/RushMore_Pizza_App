import random 
import json #simple database for storing orders
from datetime import datetime #responsible for timestampinf orders
import os #responsible for managing the database files


pizzadata = {
    "1": {"name": "Classic", "price": 3.4},
    "2": {"name": "Chicken", "price": 4.5},
    "3": {"name": "Pepperoni", "price": 4.0},
    "4": {"name": "Deluxe", "price": 6.0},
    "5": {"name": "Vegetable", "price": 4.0},
    "6": {"name": "Chocolate", "price": 12.0},
    "7": {"name": "Cheese", "price": 5.0}
}

pizzadata.update({
    "8": {"name": "Hawaiian", "price": 7.0},
    "9": {"name": "Greek", "price": 8.0}
})


"""
data to save: order date and time, pizza_type, order_type, quantity, total price, discount applied
"""
ORDERDB_FILE = 'pizza_orders.json'  #database file name
def save_order_to_json(pizza_type, order_type, quantity, price, discount):
    order = {
        'order_datetime': datetime.now().strftime('%Y-%m-%d-%H:%M:%S'),
        'pizza_type': pizza_type,
        'order_type': order_type,
        'quantity': quantity,
        'total_price': price,
        'discount_applied': discount
    }

    if os.path.exists(ORDERDB_FILE):
        with open(ORDERDB_FILE, 'r+', encoding='utf-8') as file:
            try:
                data = json.load(file)
            except json.JSONDecodeError:
                data = []
            data.append(order)
            file.seek(0) #moves the cursor to the beginning of the file
            json.dump(data, file, indent=4)
    else:
        with open(ORDERDB_FILE, 'w', encoding='utf-8') as file:
            json.dump([order], file, indent=4)  

def calculate_payment(price, quantity, discount_rate=0.0):
    total = price * quantity
    discount = total * discount_rate
    return total - discount 

def handle_box_order(pizza_name, price, pizza_id, special_id):
    """
    Process box order quantity and payments
    """
    while True:
        qty_input = input("How many box(es) do you want? (or type 'q' to cancel): ").strip()
        if qty_input.lower() == 'q':
            print("Box order cancelled")
            break
        elif qty_input.isdigit():
            quantity = int(qty_input)
            break
        else:
            print("Please enter a valid number.")

    #discount and payment
    discount_rate = 0.0
    if pizza_id == special_id:
        discount_rate = 0.25
        discount_display = "25% Pizza of the Day discount"
    elif 5 <= quantity < 10:
        discount_rate = 0.10
        discount_display = "10% bulk discount"
    elif quantity >= 10:
        discount_rate = 0.20
        discount_display = "20% bulk discount"
    else:
        discount_display = "None"
    
    discount_applied = discount_rate > 0.0
    total = calculate_payment(price=price, quantity=quantity, discount_rate=discount_rate) #to calculate the total
    print(f"Your payment is ${total:.2f} for {quantity} of {pizza_name} Pizza Box(es).")
    if discount_applied:
        print(f"A discount of {int(discount_rate * 100)}% was applied.")

    print("\n🧾 --- Rushmore Pizza Receipt ---")
    print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Item: {pizza_name} Pizza (Box)")
    print(f"Quantity: {quantity}")
    print(f"Unit Price: ${price:.2f}")
    print(f"Discount: {discount_display}")
    print(f"Total: ${total:.2f}")
    print("-" * 32)

    save_order_to_json(pizza_type=pizza_name, order_type='Box', quantity=quantity, price=total, discount=discount_applied)

def handle_slice_order(pizza_name, slice_price, pizza_id, special_id):
    """
    Process slice order quantity and payments
    """
    while True:
        qty_input = input("How many slices do you want? (or type 'q' to cancel): ").strip()
        if qty_input.lower() == 'q':
            print("Slice order cancelled")
            break
        elif qty_input.isdigit():
            quantity = int(qty_input)
            if quantity > 16:
                print(" Maximum of 16 slices per order. Please try again.")
                continue
        else:
            print("Please enter a valid number.")

    #discount for slices
    discount_rate = 0.0
    if pizza_id == special_id:
        discount_rate = 0.25
        discount_display = "25% Pizza of the Day discount"
    elif quantity >= 8: 
        discount_rate = 0.05
        discount_display = "5% slice discount" 
   
    discount_applied = discount_rate > 0.0
    total = calculate_payment(price=slice_price, quantity=quantity, discount_rate=discount_rate)

    print(f"Your payment is ${total:.2f} for {quantity} of {pizza_name} Pizza Slice(s).")
    if discount_applied:
        print(f"A 5% discount was applied for ordering {quantity} slices.")

    print("\n🧾 --- Rushmore Pizza Receipt ---")
    print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Item: {pizza_name} Pizza (Slice)")
    print(f"Quantity: {quantity}")
    print(f"Unit Price: ${slice_price:.2f}")
    print(f"Discount: {discount_display}")
    print(f"Total: ${total:.2f}")
    print("-" * 32)
    
    save_order_to_json(pizza_type=pizza_name, order_type='Slices', quantity=quantity, price=total, discount=False)

def pizza_selection_order(pizza_type, special_id):
    """
    Handling pizza type based on boxes or slices
    """
    if pizza_type in pizzadata:
        pizza = pizzadata[pizza_type]
        name = pizza["name"]
        price = pizza["price"] #per box
        slice_price = round(price / 8, 2)
        #pizza details
        print(f"You selected {name}\nPrice - ${price} per box | ${slice_price} per slice")
        #select eiher box or slices
        while True:
            choice = input("Select 'B' for Box or 'S' for Slice (or 'q' to cancel): ").strip().upper()
            if choice == 'B':
                handle_box_order(pizza_name=name, price=price, pizza_id=pizza_type, special_id=special_id) #handle box order
                break
            elif choice == 'S':
                handle_slice_order(pizza_name=name, slice_price=slice_price, pizza_id=pizza_type, special_id=special_id) #handle slice order
                break
            elif choice == 'Q':
                print("Order cancelled!")
                break
            else:
                print("Select either B, S or q")
    else:
        print("We do not have this pizza flavour for now, maybe later")


# main pizza order system
def main_system():
    # 🎉 Select Pizza of the Day
    special_id = random.choice(list(pizzadata.keys()))
    special_pizza = pizzadata[special_id]["name"]

    while True:
        print("Welcome to Rushmore Pizzeria\nTake a look at our new Menu: ")
        print(f"Pizza of the Day: {special_pizza} — Enjoy 25% OFF on this pizza today!\n")
        #display menu by iterating over the dictionary
        for key,value in pizzadata.items():
            print (f"{key}: {value['name']} - ${value['price']}")
        
        print("Pick your choice from (1-9) and we serve you right away!\n or type in 'q' to quit: ")
        #make a selection
        choice = input("What do you want to pick? ").strip().lower()
        if choice == 'q':
            print("Goodbye and Have a nice day!\n\t Come back another time...")
            break
        elif choice in pizzadata:
            pizza_selection_order(choice, special_id) #order handling
        else:
            print("Invalid input, please try again!")

if __name__ == "__main__":
    main_system()


