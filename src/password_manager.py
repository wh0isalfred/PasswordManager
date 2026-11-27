from src.password_generator import generate_password
from database.database import create_table, insert_credential, get_credentials, get_credentials_by_service

#add password
def add_password():
    credentials = {
        "service": "",
        "email": "",
        "username": "",
        "password": ""
    }
    print("-----------------------------")
    credentials["service"] = input("What service is this password for?").lower()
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
        else:
            print("Please enter y or n.")
    insert_credential(
        credentials["service"],
        credentials["email"],
        credentials["username"],
        credentials["password"]
    )
    print(f"{credentials['service']} info saved successfully!")
    return credentials

def view_credentials():
    credentials_list = get_credentials()
    if not credentials_list:
        print("No saved credentials.")
    else:
        show_all = input("Do you want to view all saved credentials? (y/n): ")
        if show_all.lower() == "y":
            print("======= SAVED CREDENTIALS =======")
            for index, cred in enumerate(credentials_list, start=1):
                print(
                    f"{index}. Service: {cred[1]}\n"
                    f"   Email: {cred[2]}\n"
                    f"   Username: {cred[3]}\n"
                    f"   Password: *********"
                )
        elif show_all.lower() == "n":
            service_name = input("Enter the service name to view its credentials: ").lower()
            service_credentials = get_credentials_by_service(service_name)
            if not service_credentials:
                print(f"No credentials found for service: {service_name}")
            else:
                print(f"======= CREDENTIALS FOR {service_name} =======")
                for index, cred in enumerate(service_credentials, start=1):
                    print(
                        f"{index}. Service: {cred[1]}\n"
                        f"   Email: {cred[2]}\n"
                        f"   Username: {cred[3]}\n"
                        f"   Password: *********"
                    )


if __name__ == "__main__":
    create_table()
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
            view_credentials() 
        elif choice == "3":
            print("Exiting Password Manager....")
            break
        else:
            print("Invalid choice. Please try again.")

