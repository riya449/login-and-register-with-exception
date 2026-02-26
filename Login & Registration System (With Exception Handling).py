# Custom Exceptions
class InvalidCredentialsError(Exception):
    pass

class AccountLockedError(Exception):
    pass


def register():
    try:
        username = input("Enter username: ")
        password = input("Enter password: ")

        if len(password) < 6:
            raise ValueError("Password must be at least 6 characters!")

        with open("users.txt", "a") as file:
            file.write(username + "," + password + "\n")

        print("Registration Successful!")

    except ValueError as ve:
        print("Error:", ve)

    except Exception as e:
        print("Unexpected Error:", e)


def login():
    attempts = 0

    while attempts < 3:
        try:
            username = input("Enter username: ")
            password = input("Enter password: ")

            try:
                with open("users.txt", "r") as file:
                    users = file.readlines()
            except FileNotFoundError:
                print("No registered users found!")
                return

            found = False
            for user in users:
                u, p = user.strip().split(",")
                if u == username and p == password:
                    found = True
                    break

            if not found:
                attempts += 1
                raise InvalidCredentialsError("Invalid username or password!")

            print("Login Successful!")
            return

        except InvalidCredentialsError as ice:
            print(ice)
            print("Attempts left:", 3 - attempts)

        except ValueError:
            print("Invalid input format!")

        except Exception as e:
            print("Unexpected Error:", e)
            return

    raise AccountLockedError("Account locked due to 3 failed attempts!")


# Main Menu
while True:
    try:
        print("\n===== LOGIN SYSTEM =====")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = int(input("Enter choice: "))

        if choice == 1:
            register()

        elif choice == 2:
            try:
                login()
            except AccountLockedError as ale:
                print(ale)

        elif choice == 3:
            print("Exiting system...")
            break

        else:
            raise ValueError("Invalid menu choice!")

    except ValueError as ve:
        print("Error:", ve)

    except Exception as e:
        print("Unexpected Error:", e)