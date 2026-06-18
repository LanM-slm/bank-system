import json
from datetime import *

#read a file
class OpenAccount:
    @staticmethod
    def open():
        try:
            with open('accounts.json', 'r', encoding='utf-8') as f:
                reader = json.load(f)
                return reader
        except FileNotFoundError:
            print('Files of accounts is not exist!')

#write changes
class WriteAccount:
    @staticmethod
    def write(data):
        try:
            with open('accounts.json', 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=4)
        except FileNotFoundError:
            print('Files account is not exist!')

#index of changed element in the file
class WriteObject:
    @staticmethod
    def idx_U(obj, users):
        for idx, user in enumerate(users):
            if user['name'] == obj.name:
                return idx

#main class for creating user 
class User:
    def __init__(self, name, balance=0, saving=0, transactions=[], log=0):
        self.__name = name
        self.__balance = balance
        self.__transactions = transactions
        self.__saving = saving
        self.__log = log
    @property
    def name(self):
        return self.__name
    @name.setter
    def name(self, n):
        if len(n) > 15 and type(n) == int:
            print('*Invalid input!')
        else:
            self.__name = n
    @property
    def balance(self):
        return self.__balance
    @balance.setter
    def balance(self, amount):
        self.__balance = amount
    @property
    def saving(self):
        return self.__saving
    @saving.setter
    def saving(self, amount):
        self.__saving = amount
    @property
    def transactions(self):
        return self.__transactions
    @property
    def log(self):
        return self.__log
    @log.setter
    def log(self, time):
        self.__log = time
    def to_dict(self):
        return {'name': self.__name,
                'balance': self.__balance,
                'saving': self.__saving,
                'transactions': self.__transactions,
                'log(saving)': self.__log}

#main class that tracks actions
class Bank:
    bank_name = 'Central Bank'
    acc_total = 0
    transfer = 0
    deposit = 0
    withdraw = 0
    @staticmethod
    def find_acc(user_name, open_acc):
        if open_acc == []:
            return False, None
        for user in open_acc:
            if user['name'] == user_name:
                return True, User(user['name'], user['balance'], user['saving'], user['transactions'], user['log(saving)'])
        else:
            return False, None
    @staticmethod
    def check_acc_type(users, user_name):
        for user in users:
            if user['name'] == user:
                if user['checks'] == 'main':
                    return 'main'
                else:
                    return 'saving'
        
    def add_account(self, name, open_acc):
        new_acc = User(name)
        Bank.acc_total += 1
        open_acc.append(new_acc.to_dict())
    def view_acc(self, obj, open_acc):
        print(obj.to_dict())
    @classmethod
    def statistic(cls):
        print('TODAYS TRACKERS')
        print(20 * '=')
        print(f'Bank name: {cls.bank_name}')
        print(f'Registers: {cls.acc_total}')
        print(f'Transfers: {cls.transfer}')
        print(f'Deposits: {cls.deposit}')
        print(f'Withdraws: {cls.withdraw}')

class BankAccount(Bank):
    def deposit(self, user, amount):
        balance = user.balance + amount
        user.balance = balance
        user.transactions.append(f'+${amount}(main)')
        Bank.deposit += 1
    def withdraw(self, user, amount):
        if amount > user.balance:
            print('Not enough funds!')
            return False
        balance = user.balance - amount
        user.balance = balance
        user.transactions.append(f'-${amount}(main)')
        Bank.withdraw += 1
        return True
    def transfer(self, user, amount, saving_acc):
        if amount > user.balance:
            print('Not enough funds!')
            return False
        user.balance -= amount
        user.transactions.append(f'-${amount}(main)')
        saving_acc.deposit(user, amount)
        Bank.transfer += 1
        return True

class SavingAccount(Bank):
    def deposit(self, user, amount):
        if user.log == 0:
            now = datetime.now()
            user.log = now.isoformat()
            balance = user.saving + amount
            user.saving = balance
            user.transactions.append(f'+${amount}(saving)')
            Bank.deposit += 1
        else:
            balance = user.saving + amount
            user.saving = balance
            user.transactions.append(f'+${amount}(saving)')
            Bank.deposit += 1
    def procent(self, user):
        now = datetime.now()
        t = timedelta(days=30)
        if now - datetime.fromisoformat(user.log) >= t:
            procent = user.saving * 0.05
            user.saving += round(procent)
            user.log = datetime.now().isoformat()
        else:
            return
    def transfer(self, user, amount, bank_acc):
        if amount > user.saving:
            print('Not enough funds!')
            return False
        bank_acc.deposit(user, amount)
        bank_acc.withdraw(user, amount)
        saving = user.saving - amount
        user.saving = saving
        user.transactions.append(f'-${amount}(saving)')
        Bank.transfer += 1
        return True

