# Name: Kasithat Panya
# Student ID: 6810545450

from pathlib import Path

setting = {'port' : '',
           'allowed_users' : [], 
           'database' : 
                {'user' : '',
                  'password' : '', 
                  'timeout' : ''}
    }

choice = input("Load from 'file' or 'manual' input? ")
con = []
if choice == 'file':
    file_name = input("Enter filename: ")
    if Path(file_name).exists():
        with open(file_name, 'r', encoding = 'utf-8') as f:
            con = f.readlines()
    else:
        print(f"Error: File '{file_name}' not found.")
        exit()
else:
    print("Enter configuration (type 'DONE' to finish):")
    while True:
        tmp = input()
        if tmp == 'DONE':
            break
        con.append(tmp + '\n')
for line in con:
    line = line.strip()
    if len(line) == 0:
        continue
    if line[0] == '#':
        continue
    if not '=' in line:
        continue
    else:
        if line.startswith('database'):
            start = line.find('{')
            end = line.find('}')
            tmp = line[start+1:end].split(';')
            for data in tmp:
                if len(data) == 0:
                    continue
                key, valuee = data.split('=')
                key = key.strip()
                valuee = valuee.strip()
                setting['database'][key] = valuee
        elif line.startswith('allowed_users'):
            _, tmp = line.split('=')
            users = tmp.split(',')
            for user in users:
                user = user.strip()
                if len(user) == 0:
                    continue
                setting['allowed_users'].append(user)
        else:
            key, valuee = line.split('=')
            key = key.strip()
            valuee = valuee.strip()
            setting[key] = valuee
if not setting['port'].isdigit() or int(setting['port']) < 1 or int(setting['port']) > 65535:
    print("Validation Error: Port must be an integer between 1 and 65535.")
elif len(setting['allowed_users']) <= 0:
    print("Validation Error: Allowed users list must not be empty.")
elif len(setting['database']['user']) == 0 or len(setting['database']['password']) == 0:    
    print("Validation Error: Database dictionary must contain both 'user' and 'password' keys.")
elif not setting['database']['timeout'].isdigit() or len(setting['database']['timeout']) <= 0 or int(setting['database']['timeout']) <= 0:
    print("Validation Error: Database timeout must be a positive integer.")
else:
    print("Configuration file is valid.")
    print("Parsed Data:")
    for key, valuee in setting.items():
        if key == 'database':
            print("database:")
            for k, v in valuee.items():
                print(f"  {k}: {v}")
        elif key == 'allowed_users':
            print("allowed_users: ", end='')
            print(','.join(valuee))
        else:
            print(f"{key}: {valuee}")