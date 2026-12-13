while True:
    password = input("Enter password: ")
    has_digit = False
    has_uppercase = False
    for char in password:
        if char.isdigit():
            has_digit = True
        elif char.isupper():
            has_uppercase = True
    if len(password) < 8:
        print("Too short: use at least 8 characters.")
    elif not has_digit:
        print("Password must contain at least one digit.")
    elif not has_uppercase:
        print("Password must contain at least one uppercase letter.")
    else:
        print("Strong password accepted.")
        break