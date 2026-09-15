balance = 20000
while True:
    print("1.Check Balance")
    print("2.Deposit Money")
    print("3.Withdraw Money")
    print("Exit")
    choice = input("enter choice:")
    if choice=="1":
        print("Balance:",balance)
    elif choice=="2":
        amount = int(input("enter deposit amount"))
        if amount>0:
            balance+=amoount
        else:
            print("invalid amount")
    elif choice=="3":
        amount = int(input("enter withdrawl amount"))
        if 0<amount<=balance:
            balance+=amount
        else:
            print("invalid amount or insufficient balance")
    elif choice=="4":
        break
    else:
        print("invalid choice")

    
    
