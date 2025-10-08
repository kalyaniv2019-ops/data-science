# class BankAccount:
#     def __init__(self, account_number, holder_name, balance=0):
#         self.account_number = account_number
#         self.holder_name = holder_name
#         self.balance = balance

#     def deposit(self, amount):
#         if amount > 0:
#             self.balance += amount
#             print(f"Deposited ₹{amount}. New balance: ₹{self.balance}")
#         else:
#             print("Deposit amount must be positive.")

#     def withdraw(self, amount):
#         if amount > self.balance:
#             print("Insufficient balance!")
#         elif amount <= 0:
#             print("Withdraw amount must be positive.")
#         else:
#             self.balance -= amount
#             print(f"Withdrawn ₹{amount}. New balance: ₹{self.balance}")

#     def check_balance(self):
#         print(f"Account Holder: {self.holder_name}")
#         print(f"Account Number: {self.account_number}")
#         print(f"Current Balance: ₹{self.balance}")


# # Example usage:
# account1 = BankAccount(1001, "Kalyani", 5000)

# account1.check_balance()
# account1.deposit(2000)
# account1.withdraw(1500)
# account1.check_balance()







class BankAccount:
    def__init__(self, account_number, holder_name, balance=0):
    self.account_number = account_number
    self.holder_name = holder_name
    self.balance = balance


    
    def deposit(self, amount):
       if amount > 0:
         self.balance +=  amount
         print(f"Deposited ₹{amount}. New balance: ₹{self.balance}")
       else:
         print("Deposit amount must be positive.")
    
#    def deposit(self, amount):
#         if amount > 0:
#             self.balance += amount
#             print(f"Deposited ₹{amount}. New balance: ₹{self.balance}")
#         else:
#             print("Deposit amount must be positive.")
    def withdraw(self, amount):
      if amount > self.balance:
        print("Insufficient balance!")
      elif amount <= 0:
        print("Withdraw amount must be positive.")

      else:
          self.balance -= amount
          print(f"Withdraw ₹{amount}. New balance: ₹{self.balance}")




#def withdraw(self, amount):
#         if amount > self.balance:
#             print("Insufficient balance!")
#         elif amount <= 0:
#             print("Withdraw amount must be positive.")
#         else:
#             self.balance -= amount
#             print(f"Withdrawn ₹{amount}. New balance: ₹{self.balance}")
      
   
def check_balance(self):
    print(f"Account Holder: {self.holder_name}")
    print(f"Account Number: {self.account_number}")
    print(f"Current Balance: ₹{self.balance}")

    # def check_balance(self):
#         print(f"Account Holder: {self.holder_name}")
#         print(f"Account Number: {self.account_number}")
#         print(f"Current Balance: ₹{self.balance}")

# Example usage:
account1 = BankAccount(1001, "Mimmi", 5000)

account1.check_balance()
account1.deposit(2000)
account1.withdraw(1500)
account1.check_balance()


# # Example usage:
# account1 = BankAccount(1001, "Kalyani", 5000)

# account1.check_balance()
# account1.deposit(2000)
# account1.withdraw(1500)
# account1.check_balance()



