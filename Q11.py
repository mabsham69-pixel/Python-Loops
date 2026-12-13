cart = {}
while True:
    print("1. Add item to cart")
    print("2. View cart")
    print("3. checkout")
    choice = input("Enter your choice (1-3): ")
    if choice == "1":
        name=input("Enter item name: ")
        price=float(input("Enter item price: "))
        cart[name] = price
        print(name, "added to cart.")
    elif choice == "2":
        if len(cart) == 0:
            print("Cart is empty.")
        else:
         total = 0
        for name, price in cart.items():
            print(f"{name}: ${price}")
            total += price
        print(f"Total: ${total}")   
    elif choice == "3":
        total = sum(cart.values())
        print(f"Total: Rs{total}")
    
        if total > 0:
            print("Thank you for shopping with us!")
        break
    else:
        print("Invalid choice. Please enter 1, 2, or 3.")
    
        
        