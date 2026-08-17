print("WELCOME TO ATM")
print("1. CHECK BALANCE")
print("2. DEPOSIT MONEY")
print("3. WITHDRAW MONEY")
print("4. EXIT")
x = int(input("ENTER YOUR CHOICE : "))
money=10000

for x in range(1,5):  
    if x==1:
        print("YOUR BALANCE IS " + str(money)+"$")
    if x==2:
        deposit = int(input("ENTER AMOUNT TO DEPOSIT : "))
        print("MONEY DEPOSITED SUCCESSFULLY")
        print("NEW BALANCE {}".format(money+deposit))
    if x==3:
        withdraw = int(input("ENTER AMOUNT TO WITHDRAW : "))
        if withdraw>money:
            print("INSUFFICIENT BALANCE")
        else:
            print("MONEY WITHDRAWN SUCCESSFULLY")
            print("NEW BALANCE {}".format(money-withdraw))
    else:
        print("THANK YOU FOR USING THE ATM")
if x!=range(1,5):
    print("PLEASE ENTER A VALID NUMBER")
