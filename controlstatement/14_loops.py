# Using for loop normally
for i in range(10,500,20):
    print(i)

# Using for loop in lists
fruits = ['apple', 'banana', 'orange']
for fruit in fruits:
    print(fruit)
    print(f"{fruit} is awesome")
    if fruit == "apple":
        print("Keeps Doctor Away")

# Finding sum and product of numbers in a list
num_list = [1,2,3,4,5]
sum = 0
prod = 1
for item in num_list:
    sum += item
    prod *= item

print(f"Sum is {sum} and Product is {prod}")