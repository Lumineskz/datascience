# Example of break
usernames = ["alice","bob", "charlie"]
while True:
    uname = input("Enter a username:")
    if uname in usernames:
        print("The username already exists please enter a unique username")
    else:
        usernames.append(uname)
        print(f"Username '{uname}' added successfully")
        break # Use of break statement


print(f"Usernames: {usernames}")


# While loop multiplication table
num = int(input("Enter a number to find multiplication:"))
i = 1
while i <= 10:
    print(f"{num} x {i} = {num*i}")
    i+=1


# Example of continue and break
print("Example of continue in a loop:")
n=1
for n in range(100):
    if (n%2 == 0):
        continue
    if(n == 51):
        break
    print(n)
    n+=1

# Searching for items in a list along with their position
a_list = ['one','three','five']
user_in = input("Enter a value to search: ")
for i,val in enumerate(a_list):
    print(i)
    print(val)
    if user_in == val:
        print(f"{user_in} found in {i} position")
        break
    print(val)

# List short-hand loops
nums = [1,2,3,4,5,6]
nums_sq = [num**2 for num in nums] 
# You can directly use loops inside the list to create a short hand solution
print(nums_sq)

# Zip functioin to print two lists combined
days = ['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday']
temp = [10,12,15,12,10,9]
# The zip function combines two list into a tuple
for val in zip(days,temp):
    print(val)

# Short Hand solution:
day_temp = {day: temp_c for day, temp_c in zip(days, temp)}
print("Days and temp short hand:")
print(day_temp)