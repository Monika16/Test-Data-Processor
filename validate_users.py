import csv
def read_users(filepath):
    users=[]
    with open(filepath, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            users.append(row)
    return users

def validate_users(user):
    if user['username'] == '' or user['password'] == '':
        return 'Invalid'
    if len(user['password']) < 6:
        return 'Weak password'
    return 'Valid'

def get_valid_users(users):
    return [u for u in users if validate_users(u) == 'Valid']

def save_valid_users(users,filepath):
    with open(filepath, 'w', newline='') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=['username', 'password'])
        writer.writeheader()
        writer.writerows(users)