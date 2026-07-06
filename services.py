from services import *
from database import users
def register(name:str, email:str, initial_deposite:int, password:str):
    
    pass
def login(account:int, password:str)->bool:
    if account in users:
        if users[account]['password'] == password:
            print(f"Welcome {users[account]['name']} to the small scale bank")
            return True
        else:
            return False
    else:
        return False
def balance(account:int)->int:
    return users[account]['balance']
def withdraw(account:int, withdraw_amount:int)->str:
    if account in users:
        if users[account]['balance'] >= withdraw_amount:
            users[account]['balance'] -= withdraw_amount
            return f"{withdraw_amount} Withdraw successful and Current Balance is {users[account]['balance']}"
        return "Insufficient Balance"
    return "Account not found"
def deposite(account:int, deposite_amount: int):
    if account in users:
        users[account]['balance'] += deposite_amount
        return f"{deposite_amount} Deposite successful and Current Balance is {users[account]['balance']}"
    return "Account not found"
def transfer(sender:int, reciever:int, transfer_amount:int):
    if reciever in users:
        curr_amount = users[sender]['balance']
        if curr_amount >= transfer_amount:
            users[sender]['balance'] -= transfer_amount
            users[reciever]['balance'] -= transfer_amount
            return f"{transfer_amount} Transfer successful and \ Current Balance is{users[sender]['balance']}"
        return "Insufficient Balance"
    return "Receiver account not Found"
def ministatement(account:int):
    return "Ministatement under development process"
def logout():
    return "Thank you for using small scale bank service, Bye Bye..."

