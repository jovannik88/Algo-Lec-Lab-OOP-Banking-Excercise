class Account:
    def __init__(self, balance=500000):
        # initialize balance
        if balance >= 500000:
            self.balance = balance
        else:
            self.balance = 500000  # default minimum

    def getBalance(self):
        return self.balance

    def deposit(self, amt):
        if amt > 0:
            self.balance += amt
            return True
        return False

    def withdraw(self, amt):
        if amt > 0 and amt <= self.balance:
            self.balance -= amt
            return True
        return False

class Customer :
    def __init__(self,first_name,last_name,AccountClass):
        self.first_name = str(first_name)
        self.last_name = str(last_name)
        self.account=AccountClass
    def getfirstname(self):
        return  self.first_name
    def getlastname(self):
        return self.last_name
    def getaccount(self):
        return self.account
    def setAccount(self, acct: Account):
        if isinstance(acct, Account):
            self.account= acct
        else:
            print(" Invalid account: must be an Account object")
class Bank:
    def __init__(self, bankname: str):
        self.bankName = bankname
        self.customers = []                  
        self.numberOfCustomers = 0

    def addCustomer(self, f: str, l: str):
        new_customer = Customer(f, l, None)  # pass None as account initially
        self.customers.append(new_customer)
        self.numberOfCustomers += 1

    def getNumOfCustomers(self) -> int:
        return self.numberOfCustomers

    def getCustomer(self, index: int):
        if 0 <= index < self.numberOfCustomers:
            return self.customers[index]
        return None

#test
bank=Bank("abc")
bank.addCustomer("Yanto","Tzy")
cust1 = bank.getCustomer(0)
cust1.setAccount(Account(1000000))

print(bank.bankName)
print(cust1.getfirstname(), cust1.getlastname())
print("Balance:", cust1.getaccount().getBalance())