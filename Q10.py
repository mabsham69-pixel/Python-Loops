balance = 10000
history = []
while True:
    print("\n--- Bank Menu ---")
    print("1. deposit")
    print("2. withdraw")
    print("3. check balance")
    print("4. exit")
    
    choice = input("Enter your choice (1-4): ")
    if choice == "1":
        amount = float(input("Enter amount to deposit: "))
        balance += amount
        history.append(f"Deposited: Rs{amount}")
        print(f"Rs{amount} deposited successfully.")
    elif choice == "2":
        amount = float(input("Enter amount to withdraw: "))
        if amount > balance:
            print("Insufficient balance.")
        else:
            balance -= amount
            history.append(f"Withdrew: Rs{amount}")
            print(f"Rs{amount} withdrawn successfully.")
    elif choice == "3":
        print(f"Current balance: Rs{balance}")
    elif choice == "4":
        print("Transaction history:")
        for transaction in history:
            print(transaction)
        print("Thank you for using our ATM!")
        break
    else:
        print("Invalid choice. Please enter 1, 2, 3, or 4.")