def is_common_password(password):
    try:
        with open("common_passwords.txt", "r") as file:
            lines = file.read().splitlines()
            return password.lower() in [line.lower() for line in lines]
    except FileNotFoundError:
        print("Error: common password list not found. Skipping this check.")
        return False