import mysql.connector

import hashlib
import secrets
import hmac
import mysql.connector

mydb = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="",
    database="dataverse",
    port=3306
)

if mydb.is_connected():
    print("Connected to the database")

class Bankapp:

    def __init__(self):
        pass
    

    def mainpage(self, user=None):

        while True:
            print("""
                        Welcome to ORE'S bank
                        1. Sign up
                        2. Log in
                        3. Deposit
                        4. Withdraw
                        5. Check Balance
                        6. Logout
                    """)
            choice = input("choice: ")

            if choice == "1":
                self.signup()

            elif choice == "2":
                user = self.login()

            elif choice == "3":
                if user:
                    self.deposit(user)
                else:
                    print("please log in frist")

            elif choice == "4":
                if user:
                    self.withdraw(user)
                else:
                    print("please log in frist")

            elif choice == "5":
                if user:
                    self.check_balance(user)
                else:
                    print("please log in frist")

            elif choice == "6":
                print("Logged out successfully")
                user = None

            else:
                print("invalid option")

    def signup(self):
                    name = input("Enter your name: ").strip()
                    email = input("Enter your email: ").strip()
                    password = input("Create a password: ").strip()

                    account_no = input("Enter your account number: ").strip()

                    balance = 0.00

                    cursor = mydb.cursor()
            
                    sql = """
                        INSERT INTO user (fullname, email, password, account_, balance)
                        VALUES (%s, %s, %s, %s, %s)
                        """
                    
                    cursor.execute(sql, (name, email, password, account_no, balance))
                    mydb.commit()
                    print("Account created successfully")
        
                    cursor.close()
    
    def login(self):
        name = input("Enter your name: ").strip()
        password = input("Enter your password: ").strip()

        cursor = mydb.cursor()
        sql = "SELECT * FROM user WHERE fullname = %s AND password = %s"
        values = (name, password)
        
        cursor.execute(sql, values)
        user = cursor.fetchone()

        if user:
            print("Login successful")
            cursor.close()
            return user
        else:
            print("Invalid name or password")
            cursor.close()
            return None


    def deposit(self, user):
        amount = float(input("Enter amount to deposit: "))
            
        if amount > 0:
            cursor = mydb.cursor()

            sql = "UPDATE user SET balance = balance + %s WHERE id = %s"
            values = (amount, user[0]) 

            cursor.execute(sql, values)
            mydb.commit()

        
            print("successful")

            cursor.close()

            self.check_balance(user)

        else:
            print("Amount must be greater than zero")

    def withdraw(self, user):
            amount = float(input("Enter amount to withdraw: "))
    
            if amount < 1:
                print("Amount cannot be less than 1")
            
            else:
                cursor = mydb.cursor()
                sql = """
                UPDATE user 
                SET balance = balance - %s
                WHERE id = %s AND balance >= %s
                """
                values = (amount, user[0], amount)

                cursor.execute(sql, values)
                mydb.commit()

                if cursor.rowcount > 0:
                    print("Withdrawal successful")
                    self.check_balance(user)
                else:
                    print("Insufficient funds")

                cursor.close()

    def check_balance(self, user):
        cursor = mydb.cursor()
        
        sql = "SELECT balance FROM user WHERE id = %s"
        values = (user[0],)

        cursor.execute(sql, values)

        result = cursor.fetchone()

        if result:
            print("Your current balance is:", result[0])
        else:
            print("User not found")
        
        cursor.close()

bank = Bankapp()
bank.mainpage()