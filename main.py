import validate_users as vu

def get_users():
    try:
        return vu.read_users('data/users.csv')
    except FileNotFoundError:
        print("File not found")

data = get_users()
print("All users:\n", data)

# Validate the users
print("\nUsers are valid or Invalid:")
for user in data:
    result = vu.validate_users(user)
    print(user, result)

# Print only Valid_users
print("\nValid users:\n",vu.get_valid_users(data))

# Save valid_users to csv file
def write_valid_users():
    try:
        vu.save_valid_users(vu.get_valid_users(data),'data/valid_users.csv')
    except FileNotFoundError:
        print("File not found")
write_valid_users()