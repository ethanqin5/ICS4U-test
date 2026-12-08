totalattempts = 0
again = "y"
while again == "y":

    print("welcome to The Login Page!")
    name = input("Enter your username: ")
    password = input("Enter your password: ")
    role = 0
    if name == "admin01":
        if password == "Admin2026":
            print("Welcome, Administrator!")
            role = 1
    if name == "manager01":
        if password == "Manage2026":
            print("Welcome, Manager!")
            role = 2
    if name == "staff01":
        if password == "Staff2026":
            print("Welcome, Employee!")
            role = 3

    if name != "admin01" or name != "manager01" or name != "staff01":
        if password != "Admin2026" or password != "Manage2026" or password != "Staff2026":
            print("Wrong password or bad username, try again!")

    if role == 1:
        print("view company files:")
        print("Edit company files:")
        print("Manage employee accounts:")
        print("View security reports:")

    if role == 2:
        print("view company files:")
        print("Edit company files:")
        print("view security reports:")

    if role == 3:
        print("view company files:")

    again = print(input("Do you wish to log out? (y/n): "))

