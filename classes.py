import json

class OpenAccount:
    @staticmethod
    def open():
        try:
            with open('accounts.json', 'r', encoding='utf-8') as f:
                reader = json.load(f)
                return reader
        except FileNotFoundError:
            print('Files of accounts is not exist!')

class WriteAccount:
    @staticmethod
    def write(data):
        try:
            with open('accounts.json', 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=4)
        except FileNotFoundError:
            print('Files account is not exist!')

class User:
    def __init__(self, name, balance=0, transactions=[], checks=[]):
        self.__name = name
        self.__balance = balance
        self.__transactions = transactions
        self.__checks = checks
    @property
    def name(self):
        return self.__name
    @name.setter
    def name(self, n):
        if len(n) > 15 and type(n) == int:
            print('Enter current name!')
        else:
            self.__name = n
    @property
    def balance(self):
        return self.__balance
    @property
    def transactions(self):
        return self.__transactions
    @property
    def checks(self):
        return self.__checks
    def to_dict(self):
        return {'name': self.__name,
                'balance': self.__balance,
                'transactions': self.__transactions,
                'checks': self.__checks}
    
class Bank:
    bank_name = 'Central Bank'
    def __init__(self):
        self.acc_total = 0
    @staticmethod
    def find_acc(user_name, open_acc):
        if open_acc == []:
            return False
        for user in open_acc:
            if user['name'] == user_name:
                return True
        else:
            return False

    def add_account(self, name, open_acc):
        new_acc = User(name)
        open_acc.append(new_acc.to_dict())


