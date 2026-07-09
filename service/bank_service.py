from models.user import User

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