accountinfo = {
    "name": "asmita",
    "account_number": "1232435679987",
    "balance": 50000,
    "pin": 2209,
    "attempts": 3
}

print("===== WELCOME TO ATM =====")

while accountinfo["attempts"] > 0:
    entered_pin = int(input("Enter PIN: "))

    if entered_pin == accountinfo["pin"]:

        while True:
            print("\n===== ATM MENU =====")
            print("1. Check Balance")
            print("2. Withdraw Money")
            print("3. Deposit Money")
            print("4. Account Details")
            print("5. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                print("Available Balance:", accountinfo["balance"])

            elif choice == "2":
                amount = int(input("Enter amount to withdraw: "))

                if amount <= accountinfo["balance"]:
                    accountinfo["balance"] -= amount
                    print("Withdrawal Successful!")
                    print("Remaining Balance:", accountinfo["balance"])
                else:
                    print("Insufficient Balance!")

            elif choice == "3":
                amount = int(input("Enter amount to deposit: "))
                accountinfo["balance"] += amount
                print("Deposit Successful!")
                print("Updated Balance:", accountinfo["balance"])

            elif choice == "4":
                print("\n===== ACCOUNT DETAILS =====")
                print("Name:", accountinfo["name"])
                print("Account Number:", accountinfo["account_number"])
                print("Balance:", accountinfo["balance"])

            elif choice == "5":
                print("Thank You For Using ATM!")
                break

            else:
                print("Invalid Choice!")

        break

    else:
        accountinfo["attempts"] -= 1
        print("Wrong PIN!")
        print("Attempts Left:", accountinfo["attempts"])

if accountinfo["attempts"] == 0:
    print("Account Blocked! Too Many Wrong Attempts.")