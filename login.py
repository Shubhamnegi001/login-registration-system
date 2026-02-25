#secure login system with exception handling 

#At fist we have to define the custom exception 

class InvalidCredentialsError(Exception):
    pass

class AccountLockedError(Exception):
    pass


FILENAME = "users.txt"
MAX_ATTEMPTS = 3


def register_user():
    try:
        username = input("Enter New Username : ")
        password = input("Create New Password : ")
        if len(password) < 8:
            raise Exception("Password should of atleast 8 character.")
        
        confirm = input("Confirm Password")
        if confirm != password:
            raise Exception("Password Doesn't Match.")
        #now we check the duplicates username 
        try:
            with open(FILENAME, "r") as file:
                users = file.readlines()
            
            for user in users:
                u, p = user.strip().split(",")
                if u == username:
                    raise Exception("Username already existed..")
        except FileNotFoundError:
            pass

        with open(FILENAME, "a") as file:
            file.write(f"{username},{password}")
        
        print("Registration Successful.")

    except Exception as e:
        print("Errors : ", e)

#now second feature login 

def login():
    attempt = 0

    while attempt < MAX_ATTEMPTS:
        try:
            username = input("Enter Username : ")
            password = input("Enter Password : ")
    
            with open(FILENAME, "r") as file:
                users = file.readlines()
    
                for user in users:
                    u, p = user.strip().split(",")
                    if u == username and p == password:
                        print("Login Successful.")
                        return
                
                attempt += 1
    
                raise InvalidCredentialsError("Invalid Username and Password.")
    
        except FileNotFoundError:
            print("No Registered user found.")
            return
        
        except InvalidCredentialsError as e:
            print(e)
            print("Attempts Left : ", MAX_ATTEMPTS - attempt)
        
        except ValueError:
            print("Invalid Input.")
    
    raise AccountLockedError("Account Locked Due to Multiple Failed Attempts.")


#main menu

while True:
    try:
        print("===== LOGIN SYSTEM =====")
        print("1. Register.")
        print("2. Login.")
        print("3. Exit.")

        choice = int(input("Enter Choice (1/3) : "))

        if choice == 1:
            register_user()
        
        elif choice == 2:
            login()
        
        elif choice == 3:
            print("Thanks For Exiting.")
            break
        else:
            print("Invalid Choice.")
    
    except AccountLockedError:
        break

    except ValueError:
        print("Invalid Input.")
    
    except Exception as e:
        print("Unexpected Error Occured.")


