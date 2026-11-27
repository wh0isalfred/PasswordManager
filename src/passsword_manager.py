from password_generator import generate_password

# saved credentials
saved_credentials = []

#add password
def add_password():
    credentials = {
        "service": "",
        "email": "",
        "username": "",
        "password": ""
    }
    print("-----------------------------")
    credentials["service"] = input("What service is this password for?")
    credentials["email"] = input("What is your email address? ")
    ## my custom email incase too lazy to input a value
    if credentials["email"] == "":
        credentials["email"] = "alfredenyinna03@gmail.com"
    credentials["username"] = input("What is your username? ")
    ## my custom username incase too lazy to input a value
    if credentials["username"] == "":
        credentials["username"] = "Alfred Enyinna"
    print("-----------------------------")
    while True:
        credentials["password"] = generate_password()
        print(f"Your generated password is: {credentials['password']}")
        print("-----------------------------")
        save_password = input("Save password? (y/n): ")
        if save_password.lower() == "n":
            continue
        elif save_password.lower() == "y":
            print("Great!")
            break
    saved_credentials.append(credentials)
    print(f"{credentials['service']} info saved successfully!")
    return credentials


if __name__ == "__main__":
    print(f"| Your Password Manager |")
    print("--------------------------")
    while True:
        print("1. Add Password")
        print("2. View Saved Passwords")
        print("3. Exit")
        choice = input("Enter your choice (1/2/3): ")
        if choice == "1":
            add_password()
        elif choice == "2":
            if not saved_credentials:
                print("No saved credentials.")
            else:
                print("======= SAVED CREDENTIALS =======")      
                for index, credentials in enumerate(saved_credentials, start=1):
                    print(
                        f"{index}. Service: {credentials['service']}\n"
                        f"   Email: {credentials['email']}\n"
                        f"   Username: {credentials['username']}\n"
                        f"   Password: *********"
                    )        
        elif choice == "3":
            print("Exiting Password Manager....")
            break
        else:
            print("Invalid choice. Please try again.")

