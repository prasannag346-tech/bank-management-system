
# main
from services import *
if __name__ == "__main__":

    print("Welcome to the small scale bank")
    print("1. Register \n 2. Login")
    choice = int(input("Select Your Choice: "))

     

     # calling register function
    if choice == 1:
        print("Registration Page Under development process....")

     # calling login Function
    elif choice == 2:
        account = int(input("Enter Your account number:"))
        password = input("Enter your password:")
        login_val = login(account=account, password=password)

        while True:
            print("The Small scale Bank Providing services")
            print("1. Balance \n 2. Withdraw \n 3. Deposite \n 4. Transfer \n 5. Ministatement \n 6. Logout")
            choice = int(input("Enter your choice(1-6):"))

            if choice == 1:
                #call Balance Function
                current_balance = balance(account=account)
                print(f"Current Balance is:{current_balance}")

            elif choice == 2:
                amount = int(input("Enter your withdraw amount:"))
                # call withdraw function
                res = withdraw(account=account, withdraw_amount=amount)
                print(res)
            
            elif choice == 3:
                #call deposite function
                amount = int(input("Enter your withdraw amount:"))
                # call deposite function
                res = deposite(account=account, deposite_amount=amount)
                print(res)
            
            elif choice == 4:
                #call transfer function
                reciever_account = int(input("Enter the Receiver account number:"))
                transfer_amount = int(input("Enter your transfer amount:"))
                current_balance = transfer(sender=account, reciever=reciever_account, transfer_amount=transfer_amount)
                print(current_balance)
                
            elif choice == 5:
                # call ministatement Function
                # amount = int(input("Enter your withdraw amount:"))
                res = ministatement(account=account)
                print(res)

            elif choice == 6:
                print(logout())
                exit()

            else:
                print("Invalid choice, select in between 1-6")

        print("Invalid login credentials")
        print("Invalid credentials. please try again")
    else:
        print("Invalid choice, select the valid choice (1-2)")
                


            


