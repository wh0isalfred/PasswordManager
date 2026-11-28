from getpass import getpass
from nacl.exceptions import CryptoError
from src.password_generator import generate_password
from src.encryption import encrypt_data, decrypt_data
from src.vault import create_vault, unlock_vault
from database.database import (
    create_tables,
    get_vault,
    get_encrypted_credentials,
    insert_encrypted_credentials,
    update_encrypted_credential
)


def normalize(value):
    return value.strip().casefold()


def collect_account_details(include_password):
    service = input("What service is this password for? ").strip()
    email = input("What email address is associated with this account? ").strip()
    username = input("What is the username? ").strip()

    if not service:
        print("Service name cannot be empty.")
        return None

    credentials = {
        "service": service,
        "email": email,
        "username": username,
        "password": ""
    }

    if include_password:
        credentials["password"] = getpass("Enter the password: ")
        if not credentials["password"]:
            print("Password cannot be empty.")
            return None

    return credentials


def load_credentials(key):
    credentials = []

    for credential_id, ciphertext, nonce in get_encrypted_credentials():
        record = decrypt_data(ciphertext, nonce, key)
        credentials.append((credential_id, record))

    return credentials


def save_credential(credentials, key):
    try:
        saved_credentials = load_credentials(key)
    except (CryptoError, ValueError, TypeError):
        print("A saved record could not be decrypted. No changes were made.")
        return

    matching_record = None

    for credential_id, saved in saved_credentials:
        same_service = normalize(saved["service"]) == normalize(credentials["service"])
        same_email = normalize(saved["email"]) == normalize(credentials["email"])
        same_username = normalize(saved["username"]) == normalize(credentials["username"])

        if same_service and same_email and same_username:
            matching_record = credential_id
            break

    if matching_record is not None:
        print("An account with this service, email and username already exists.")
        replace = input("Replace the existing credentials? (y/n): ").strip().lower()

        if replace != "y":
            print("Nothing was changed.")
            return

        master_password = getpass("Enter your master password to confirm: ")

        try:
            unlock_vault(master_password)
        except ValueError:
            print("Master password verification failed. Nothing was changed.")
            return

        ciphertext, nonce = encrypt_data(credentials, key)

        if update_encrypted_credential(matching_record, ciphertext, nonce):
            print("Password updated successfully.")
        else:
            print("The existing credential could not be updated.")
        return

    ciphertext, nonce = encrypt_data(credentials, key)
    insert_encrypted_credentials(ciphertext, nonce)
    print("Password saved successfully.")


def add_password(key):
    print("\n======= ADD PASSWORD =======")
    credentials = collect_account_details(include_password=True)

    if credentials is not None:
        save_credential(credentials, key)


def create_password(key):
    print("\n======= CREATE PASSWORD =======")
    credentials = collect_account_details(include_password=False)

    if credentials is None:
        return

    while True:
        generated_password = generate_password()
        print(f"\nGenerated password: {generated_password}")
        accepted = input("Save this password? (y/n): ").strip().lower()

        if accepted == "y":
            credentials["password"] = generated_password
            save_credential(credentials, key)
            return

        if accepted == "n":
            print("Generating another password...")
            continue

        print("Please enter y or n.")


def reveal_credential(credentials):
    print("\n======= CREDENTIAL DETAILS =======")
    print(f"Service: {credentials['service']}")
    print(f"Email: {credentials['email']}")
    print(f"Username: {credentials['username']}")
    print(f"Password: {credentials['password']}")


def display_credential_list(records):
    for index, (_, credentials) in enumerate(records, start=1):
        print(
            f"{index}. {credentials['service']}\n"
            f"   Email: {credentials['email']}\n"
            f"   Username: {credentials['username']}\n"
            "   Password: ********"
        )


def choose_credential_to_reveal(records):
    if not records:
        return

    choice = input("\nEnter the number of the password to reveal, or press Enter to go back: ").strip()

    if not choice:
        return

    if not choice.isdigit():
        print("Please enter a valid number.")
        return

    index = int(choice) - 1

    if index < 0 or index >= len(records):
        print("That number is not in the list.")
        return

    reveal_credential(records[index][1])


def view_password(key):
    print("\n======= VIEW PASSWORD =======")

    try:
        records = load_credentials(key)
    except (CryptoError, ValueError, TypeError):
        print("A saved record could not be decrypted.")
        return

    if not records:
        print("No saved passwords yet.")
        return

    print("1. View all passwords")
    print("2. View a specific service")
    print("3. Back")

    choice = input("Choose an option: ").strip()

    if choice == "1":
        display_credential_list(records)
        choose_credential_to_reveal(records)
        return

    if choice == "2":
        service = input("Enter the service name: ").strip()
        matches = [
            record for record in records
            if normalize(record[1]["service"]) == normalize(service)
        ]

        if not matches:
            print(f"No credentials found for {service}.")
            return

        display_credential_list(matches)
        choose_credential_to_reveal(matches)
        return

    if choice != "3":
        print("Invalid choice.")


def setup_or_unlock_vault():
    if get_vault() is None:
        print("\nNo vault exists yet. Let's create one.")
        while True:
            master_password = getpass("Create a master password: ")

            if not master_password:
                print("Master password cannot be empty.")
                continue

            confirmation = getpass("Confirm your master password: ")

            if master_password != confirmation:
                print("The passwords do not match. Try again.")
                continue

            try:
                return create_vault(master_password)
            except ValueError as exc:
                print(exc)
                return None

    print("\nYour vault is locked.")

    while True:
        master_password = getpass("Enter your master password: ")

        try:
            return unlock_vault(master_password)
        except ValueError as exc:
            print(exc)


def main():
    create_tables()
    key = setup_or_unlock_vault()

    if key is None:
        return

    try:
        while True:
            print("\n========== PASSWORD MANAGER ==========")
            print("1. Add password")
            print("2. Create password")
            print("3. View password")
            print("4. Exit")

            choice = input("Select an option: ").strip()

            if choice == "1":
                add_password(key)
            elif choice == "2":
                create_password(key)
            elif choice == "3":
                view_password(key)
            elif choice == "4":
                print("Locking vault and exiting...")
                break
            else:
                print("Invalid choice. Please try again.")
    except (KeyboardInterrupt, EOFError):
        print("\nLocking vault and exiting.")
    finally:
        key = None


if __name__ == "__main__":
    main()
