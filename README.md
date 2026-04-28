## **Project name: Test Data Processor**

In this project we validate user data (username, password) and return valid data to test.

### **Files in Project:**

#### **data** directory contains 2 csv files:
- users.csv: it contains username and password.
- valid_users.csv: valid users from the users list are written to this file.

#### **validate_users.py** contains all the functions:
- read_users(filepath): reads username and password from users.csv file.
- validate_users(user): checks if user is valid. if username or password is null it returns invalid and if password length is less than 6 then it returns weak password.
- get_valid_users(users): returns a list of valid users.
- save_valid_users(users,filepath): it saves all the valid users to valid_users.csv file

#### **main.py**:
- Reads user data
- Validates credentials
- Generates clean test data

