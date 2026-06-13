from classes import Bank, User
from classes import OpenAccount, WriteAccount 

def first(bank, open_acc, write_acc):
    user_name = input('Enter your name: ').title().lstrip().rstrip()
    flag = bank.find_acc(user_name, open_acc)
    if flag:
        print('Accaunt with that name is exist!')
    else:
        bank.add_account(user_name, open_acc)
        write_acc.write(open_acc)

def main():
    bank = Bank()
    open_acc = OpenAccount().open()
    write_acc = WriteAccount()
    print('IMPORTANT: To exit the bank system, press Ctrl+C.')
    print('1)Register')
    while True:
        try:
            user_answer = int(input('Enter a variant: '))
            if user_answer == 1:
                first(bank, open_acc, write_acc)
            else:
                print('Invalid input!')
                continue
        except ValueError:
            print('Invalid input!')
            continue
        except KeyboardInterrupt:
            print('Bye, bye!')
            exit()

#Повтор имени
main()