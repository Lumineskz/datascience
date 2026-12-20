num1 = int(input("Enter a number:"))
num2 = int(input("Enter second number:"))

if(num2>num1):
    print(f"{num2} is greater")
else:
    print(f"{num1} is greater")

# If number given by user is positive and single digit or not   
if(num1 > 0 and num1 < 10):
    print(f"{num1} is positive and single digit")

# Even check for num2
if(num2 % 2 == 0):
    print(f"The number {num2} is even")

# Divisible by both 3 and 5
if(num1 % 3 == 0 and num1 % 5 == 0):
    print("It is divisible by both 3 and 5")

# Password checking
password_saved = "123456"
password = input("Enter password:")

if (password == password_saved):
    print("Logged in successfully")