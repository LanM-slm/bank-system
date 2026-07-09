from service.bank_service import Bank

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