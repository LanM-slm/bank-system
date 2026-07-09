from utils.utils_json import write

def name_check(bank, open_acc):
    while True:
        try:
            user_name = input('Enter your name: ').title().lstrip().rstrip()
            flag, obj = bank.find_acc(user_name, open_acc)
            if flag:
                print('Account with that name already exists!')
                continue
            else:
                return user_name
        except KeyboardInterrupt:
            print('\nBye, bye!')
            exit()

def name_check2(bank, open_acc):
    try:
        user_name = input('Enter your name: ').title().lstrip().rstrip()
        flag, obj = bank.find_acc(user_name, open_acc)
        if flag:
            return obj
        else:
            print('The account does not exist!')
            while True:
                register = input('Do you want to register(y/n)? ').lower().strip()
                if  register == 'y':
                    first(bank, open_acc)
                    break
                elif register == 'n':
                    return
                else:
                    print('Invalid input!')
                    continue
    except KeyboardInterrupt:
        print('\nBye, bye!')
        exit()

def amount():
    while True:
        try:
            amount = int(input('Enter an amount: '))
            if amount < 0:
                print('Invalid input!')
                continue
            else:
                return amount
        except ValueError:
            print('Invalid input!')
            continue
        except KeyboardInterrupt:
            print('\nBye, bye!')
            exit()

def write_changes(obj, open_acc):
    idx = obj.idx_U(obj, open_acc)
    open_acc[idx] = obj.to_dict()
    write(open_acc)
    return

def Wsaving(bank_acc, saving_acc, obj, open_acc):
    print('To withdraw money from your savings account, you must first transfer the amount to your main account.')
    while True:
        try:
            transfer = input('Do you want to transfer it? (y/n): ').lower().strip()
            if transfer == 'y':
                amt = amount()
                flag = saving_acc.transfer(obj, amt, bank_acc)
                if flag:
                    write_changes(obj, open_acc)
                    print('Withdrawal successfull!')
                    break
                else:
                    return
            elif transfer == 'n':
                break
            else:
                print('Invalid input!')
                continue
        except KeyboardInterrupt:
            print('Bye, bye!')

def first(bank, data):
    name = name_check(bank, data)
    bank.add_account(name, data)
    write(data)
    print('Account created!')

def second(bank, open_acc):
    obj = name_check2(bank, open_acc)
    if obj == None:
        return
    bank.view_acc(obj, open_acc)

def third(bank, open_acc, bank_acc, saving_acc):
    obj = name_check2(bank, open_acc)
    if obj == None:
        return 
    else:
        while True:
            try:
                acc = input('You want to deposit money into your main/saving account? ').lower().strip()
                if acc == 'main':
                    amt = amount()
                    bank_acc.deposit(obj, amt)
                    write_changes(obj, open_acc)
                    print('Deposit successfull!')
                    break
                elif acc == 'saving':
                    amt = amount()
                    saving_acc.deposit(obj, amt)
                    saving_acc.procent(obj)
                    write_changes(obj, open_acc)
                    print('Deposit successfull!')
                    break
                else:
                    print('Invalid input!')
                    continue
            except KeyboardInterrupt:
                print('\nBye, bye!')
                exit()

def fourth(bank, bank_acc, saving_acc, open_acc):
    while True:
        try:
            obj = name_check2(bank, open_acc)
            if obj == None:
                return
            withdraw = input('Do you want to withdraw from your (saving) or (main) account? ').lower().strip()
            if withdraw == 'main':
                amt = amount()
                flag = bank_acc.withdraw(obj, amt)
                if flag:
                    write_changes(obj, open_acc)
                    print('Withdrawal successfull!')
                    break
                else:
                    return
            elif withdraw == 'saving':
                Wsaving(bank_acc, saving_acc, obj, open_acc)
                break
            else:
                print('Invalid input!')
                continue
        except KeyboardInterrupt:
            print('\nBye, bye!')
            exit()

def fifth(bank, bank_acc, saving_acc, open_acc):
    obj = name_check2(bank, open_acc)
    if obj == None:
        return
    amt = amount()
    flag = bank_acc.transfer(obj, amt, saving_acc)
    if flag:
        write_changes(obj, open_acc)
        print('Successfull transfer!')
    else:
        return