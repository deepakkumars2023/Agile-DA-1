def login():
    user = input("Enter username: ")
    pwd = input("Enter password: ")
    if user == "admin" and pwd == "1234":
        print("Login successful")
    else:
        print("Invalid credentials")
    print("Update done by teammate")
