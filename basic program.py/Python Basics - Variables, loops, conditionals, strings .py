correct_pin = 1234
balance = 5000

print("===================================")
print("      WELCOME TO PYTHON ATM")
print("===================================")

attempts = 0
access_granted = False

while attempts < 3:
    pin = int(input("Enter your 4-digit PIN: "))
    if pin == correct_pin:
        print("PIN Correct! Access Granted.\n")
        access_granted = True
        break
    else:
        attempts += 1
        print("Incorrect PIN. Attempts left:", 3 - attempts, "\n")

if access_granted:
    while True:
        print("---------- MAIN MENU ----------")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")
        print("--------------------------------")

        choice = int(input("Enter your choice (1-4): "))

        if choice == 1:
            print("\nYour balance is: Rs.", balance, "\n")

        elif choice == 2:
            amount = float(input("Enter amount to deposit: Rs. "))
            if amount > 0:
                balance = balance + amount
                print("\nDeposit successful! New balance: Rs.", balance, "\n")
            else:
                print("\nInvalid amount!\n")

        elif choice == 3:
            amount = float(input("Enter amount to withdraw: Rs. "))
            if amount > balance:
                print("\nInsufficient balance!\n")
            elif amount <= 0:
                print("\nInvalid amount!\n")
            else:
                balance = balance - amount
                print("\nWithdrawal successful! New balance: Rs.", balance, "\n")

        elif choice == 4:
            print("\nThank you for using the ATM. Goodbye!")
            break

        else:
            print("\nInvalid choice! Please select between 1-4.\n")

else:
    print("Too many incorrect attempts. Card blocked!")
    