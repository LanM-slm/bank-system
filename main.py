from service.bank_service import Bank
from utils.utils_json import open_data
from service.loan_service import first, second, third, fourth, fifth
from models.bankaccount import BankAccount
from models.savingaccount import SavingAccount

def main():
    bank = Bank()
    data = open_data()
    bank_acc = BankAccount()
    saving_acc = SavingAccount()
    print('IMPORTANT: To exit the bank system, press Ctrl+C.')
    print('1)Register')
    print('2)View account')
    print('3)Deposit')
    print('4)Withdraw')
    print('5)Transfer from main to saving account')
    print('6)Todays trackers')
    while True:
        try:
            user_answer = int(input('Enter a variant: '))
            if user_answer == 1:
                first(bank, data)
            elif user_answer == 2:
                second(bank, data)
            elif user_answer == 3:
                third(bank, data, bank_acc, saving_acc)
            elif user_answer == 4:
                fourth(bank, bank_acc, saving_acc, data)
            elif user_answer == 5:
                fifth(bank, bank_acc, saving_acc, data)
            elif user_answer == 6:
                bank.statistic()
            else:
                print('Invalid input!')
                continue
        except ValueError:
            print('Invalid input!')
            continue
        except KeyboardInterrupt:
            print('\nBye, bye!')
            exit()

main()