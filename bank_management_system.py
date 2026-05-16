class BankAccount:
    def __init__(self,account_number,owner,balance):
        self.account_number=account_number
        self.owner=owner
        self.balance=balance
    def deposit(self,amount):
        self.balance+=amount
        print(f"deposited = {amount}")
    def get_balance(self):
        return self.balance
    def withdraw(self,amount):
        if amount>self.balance:
            print("insufficient money")
        else:
            self.balance-=amount
            print(f" withdrawn = {amount}.new balance = {self.balance}")
    def get_details(self):
        print(f"account_number : {self.account_number}")
        print(f"owner : {self.owner}")
        print(f"Balance: {self.balance}")
bank_account=BankAccount(1234567,"najeer",1000)
bank_account.deposit(1000)
print(bank_account.get_balance())
bank_account.withdraw(600)
print(bank_account.get_balance())
print(bank_account.get_details()) 