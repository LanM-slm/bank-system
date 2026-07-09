from service.bank_service import Bank
from datetime import datetime, timedelta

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
