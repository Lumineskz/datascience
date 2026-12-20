acc = {
    1: {'name': 'lumi', 'balance': 500},
    2: {'name': 'shulabh', 'balance': 1500}
}

acc_no = int(input("Enter your account no.: "))

if acc_no not in acc:
    print("Account not found.")
else:
    print(f"{acc[acc_no]['name']}'s balance: {acc[acc_no]['balance']}, withdraw or deposit?")
    case = input("w or d: ")

    if case == "w":
        amt = int(input("Enter amount to withdraw: "))
        if amt <= 0:
            print("Amount must be greater than 0.")
        elif amt > acc[acc_no]['balance']:
            print("Insufficient balance.")
        else:
            acc[acc_no]['balance'] -= amt
            print(f"New balance: {acc[acc_no]['balance']}")

    elif case == "d":
        amt = int(input("Enter amount to deposit: "))
        if amt <= 0:
            print("Amount must be greater than 0.")
        else:
            acc[acc_no]['balance'] += amt
            print(f"New balance: {acc[acc_no]['balance']}")

    else:
        print("Invalid option. Choose 'w' or 'd'.")