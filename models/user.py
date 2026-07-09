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
    def idx_U(self, obj, users):
        for idx, user in enumerate(users):
            if user['name'] == obj.name:
                return idx