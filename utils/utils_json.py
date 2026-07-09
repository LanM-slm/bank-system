import json

def open_data():
    try:
        with open('utils/data/accounts.json', 'r', encoding='utf-8') as f:
            reader = json.load(f)
            return reader
    except FileNotFoundError:
        print('Files of accounts is not exist!')

def write(data):
    try:
        with open('utils/data/accounts.json', 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
    except FileNotFoundError:
        print('Files account is not exist!')