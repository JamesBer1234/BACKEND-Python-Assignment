
# Initialize balance
balance = 0

# Main loop
while True:
    print("\nSimple Banking System")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    # Get user choice
    choice = input("Enter your choice (1-4): ")

    # Check balance
    if choice == "1":
        print(f"Your balance is: ₦{balance:.2f}")

    # Deposit money
    elif choice == "2":
        amount = float(input("Enter amount to deposit: ₦"))
        balance += amount
        print(f"Deposit successful. New balance: ₦{balance:.2f}")

    # Withdraw money
    elif choice == "3":
        amount = float(input("Enter amount to withdraw: ₦"))
        if amount > balance:
            print("Insufficient balance!")
        else:
            balance -= amount
            print(f"Withdrawal successful. New balance: ₦{balance:.2f}")

    # Exit
    elif choice == "4":
        print("Thank you for using our banking system!")
        break

    # Invalid choice
    else:
        print("Invalid choice. Please try again.")



