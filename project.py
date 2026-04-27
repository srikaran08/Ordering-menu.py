# Menu Ordering System

# Step 1: Menu
menu = {
    1: {"name": "Burger", "price": 120},
    2: {"name": "Pizza", "price": 250},
    3: {"name": "Pasta", "price": 180},
    4: {"name": "Sandwich", "price": 100},
    5: {"name": "Coffee", "price": 80}
}

# Step 2: Cart
cart = []
total = 0

def display_menu():
    print("\n------ MENU ------")
    for key, value in menu.items():
        print(f"{key}. {value['name']} - ₹{value['price']}")
    print("------------------")

while True:
    display_menu()
    
    try:
        choice = int(input("Enter item number to order (0 to exit): "))
        
        if choice == 0:
            break
        
        if choice in menu:
            quantity = int(input("Enter quantity: "))
            
            item = menu[choice]
            cost = item["price"] * quantity
            
            cart.append({
                "name": item["name"],
                "quantity": quantity,
                "cost": cost
            })
            
            total += cost
            print(f"{item['name']} added to cart ✅")
        
        else:
            print("Invalid choice ❌")
    
    except ValueError:
        print("Please enter valid input!")

# Step 3: Bill Summary
print("\n------ BILL ------")
for item in cart:
    print(f"{item['name']} x {item['quantity']} = ₹{item['cost']}")

print("------------------")
print(f"Total Amount: ₹{total}")
print("Thank you! Visit again 😊")