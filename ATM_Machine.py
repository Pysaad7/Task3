
def atm():
    pin = "1234"       # fixed PIN
    balance = 1000.0   
    entered_pin = input("Enter your pin: ")

# If entered pin is incorrect, Repeat the process.

    while True:
        if entered_pin != pin:
            print(" Incorrect PIN! Access Denied.")
            entered_pin = input("Enter your PIN: ")
        else:
            print(" PIN Verified. Welcome!")
            break

    #  Menu loop
    while True:
        print("\n=====ATM Menu=====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print(f" Your Current Balance: {balance}")
        elif choice == "2":
            amount = float(input("Enter amount to deposit: "))
            if amount > 0:
                balance += amount
                print(f" Deposited {amount}. New Balance = {balance}")
            else:
                print("  Invalid amount!")
        elif choice == "3":
            amount = float(input("Enter amount to withdraw: "))
            if 0 < amount <= balance:
                balance -= amount
                print(f" Withdrawn {amount}. New Balance = {balance}")
            else:
                print(" Insufficient Balance or Invalid amount!")
        elif choice == "4":
            print(" Thank you for using the ATM. Goodbye!")
            break
        else:
            print(" Invalid choice! Please try again.")

atm()
