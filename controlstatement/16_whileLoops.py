n = 0
while n <= 10:
    print(n)
    n+=1

usernames = ["alice","bob", "charlie"]
while True:
    uname = input("Enter a username:")
    if uname in usernames:
        print("The username already exists please enter a unique username")
    else:
        usernames.append(uname)
        print(f"Username '{uname}' added successfully")
        break

print(f"Usernames: {usernames}")