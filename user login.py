user_name = "Ayush"
user_password = "ayush1212"

attempt = 3

while attempt > 0:
    username_input = input("Enter your username : ")
    password_input = input("Enter your password : ")

    if username_input == user_name and password_input == user_password:
        print("login successful✅")
        print("loading...your profile")
        break
    else:
        attempt -=1
        print("Incorrect username or password❌")
        print("attemptsleft :",attempt)
        
    if attempt == 0:
        print("Your account is locked🔐")
    
