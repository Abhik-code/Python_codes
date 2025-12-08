import pickle
import os
import time

user_rec = {}
if os.path.exists('Banking_data.pkl'):
    with open('Banking_data.pkl', 'rb') as f:
        user_rec = pickle.load(f)

def deposite(id):
    amt = 0
    amt = float(input("Please Enter the amount you want to deposit: ₹"))
    inner_dic = user_rec.get(id)
    Balance = float(inner_dic.get("Balance"))
    Balance += amt
    inner_dic.update({"Balance": Balance})
    print("---------------------*************************-------------------")
    print(f"Updated balance: ₹{inner_dic.get("Balance"):.2f}")
    print("---------------------*************************-------------------")
    with open('Banking_data.pkl', 'wb') as f:
        pickle.dump(user_rec, f)


def Withdraw(id):
    amt = 0
    amt = float(input("Please Enter the amount you want to withdraw: ₹"))
    inner_dic = user_rec.get(id)
    Balance = float(inner_dic.get("Balance"))
    Balance -= amt
    if Balance >= 500:
        inner_dic.update({"Balance": Balance})
        print("--------------Processing withdraw Request--------------")
        time.sleep(5)
        print(f"Amount of ₹{amt} has been withdrawn")
        print("---------------------*************************-------------------")
        print(f"Updated balance: ₹{inner_dic.get("Balance"):.2f}")
        print("---------------------*************************-------------------")
        with open('Banking_data.pkl', 'wb') as f:
            pickle.dump(user_rec, f)
    else:
        print(f"Current Balance: {inner_dic.get("Balance"):.2f}")
        print("Not enough Balance left to withdraw (min Balance: ₹500)")
        exit

def print_rec(user_input):
    inner_dic = user_rec.get(user_input)

    if inner_dic:
        print(f"----Details of the user ID {user_input}----")

        for keys, values in inner_dic.items():
            print("----------------------------------------")
            print(f"{keys:<10} : {values}")
            print("----------------------------------------")
        y = input("1.Deposite\n2.Witdraw\nYour Choice: ")

        if y == "1":
            deposite(user_input)
        elif y == "2":
            Withdraw(user_input)
        else:
            print("Please Enter the valid Choice")
            exit
    
    else:
        print("----------------------------------------")
        print(f"User ID '{user_input}' not found.")
        print("----------------------------------------")

def new_user():
    print("----------------------------------------")
    id = input("Enter the four digit Id: ")
    print("----------------------------------------")
    while id in user_rec:
        print("------------------------------------------------------")
        id = input("This ID is already take! Enter a different one: ")
        print("------------------------------------------------------")
    else:
        new = {}
        print("----------------------------------------")
        name = input("Enter your Name: ")
        acc = input("ENter a 10 digit bank account number: ")
        print("----------------------------------------")
        while len(acc) < 10:
            print("----------------------------------------------------------------------------")
            acc = input("Invalid Account Number! Please Enter a 10 digit bank account number: ")
            print("----------------------------------------------------------------------------")
        else:
            acc = ''.join(ch for ch in acc if ch.isdigit())[:10]
            print("---------------------*************************-------------------")
            print("You need to make deposit of minimum ₹500 to activate  the account")
            print("---------------------*************************-------------------")
            deposite = float(input("Enter the amount you want to deposite: ₹"))
            while deposite < 500:
                print("*****************************************************")
                deposite = float(input("Please deposite the Minimum amount mentioned to activate the account: ₹"))
                print("*****************************************************")
            else:
                print("----Congratulations!! your account is Activated----")
                new.update({"Account": acc})
                new.update({"Name": name.capitalize()})
                new.update({"Balance": deposite})
                user_rec.update({id :new})
    for key, values in new.items():
        print("---------------------*************************-------------------")
        print(f"{key:<10} : {values}")
        print("---------------------*************************-------------------")
    with open('Banking_data.pkl', 'wb') as f:
        pickle.dump(user_rec, f)

def main():
    Balance = 0

    print("----Welcome to ABC Bank----")
    x = input("1.Check account details\n2.Create a new account\nYour Input: ")

    try:
        if x == "1":
            print("---------------------*************************-------------------")
            user_input = (input("Enter the last four digits of your coustomer id XXX-XXX-"))
            print_rec(user_input)

        elif x == "2":
            print("----Thankyou for choosing our Bank----")
            new_user()
        else:
            print("*****************************************************")
            print("Please enter a valid option")
            print("*****************************************************")
            

    except KeyError:
        print("*****************************************************")
        print("Entered ID is not valid or is not available in our Bank")
        print("*****************************************************")
        exit


if __name__ == "__main__":
    main()


