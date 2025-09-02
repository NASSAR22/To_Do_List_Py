import os
import json
# Function to check if user added before or not
def authenticate_user():
    while True:
        username = input("Enter username: ")
        password = input("Enter password: ")

        # Check if user file exists
        if os.path.exists(f"{username}_tasks.json"):
            # check existing user if its password and user name is true or not 
            if check_credentials(username, password): 
                print("Authentication successful!")
                return username
            else:
                print("Invalid username or password. Please try again.")
        else:
            # Create new user account
            create_user(username, password)
            print("New user account created successfully!")
            return username
#-----------------------------------------------------------
        
# Function to check user credentials >> if its password and user name is true or not 
def check_credentials(username, password):
    try:
        with open(f"{username}_credentials.txt", "r") as file:
            saved_username, saved_password = file.read().splitlines()
            if username == saved_username and password == saved_password:
                return True
            else:
                return False
    except FileNotFoundError:
        return False

# Function to create a new user account if he doesnt have accont
def create_user(username, password):
    with open(f"{username}_credentials.txt", "w") as file:
        file.write(f"{username}\n{password}")

    # Create an empty tasks file for the new user
    with open(f"{username}_tasks.json", "w") as file:
        json.dump({}, file)