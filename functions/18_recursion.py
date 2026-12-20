# Factorial using recursion
def factorial(n):
    if n == 0:
        return 1;
    else:
        return n * factorial(n - 1)

print(factorial(4))

# Fibonacci
def fibonacci(n):
    if n <= 0:
        return 1
    elif n == 1:
        return [0]
    elif n == 2:
        return [0,1]
    else:
        fib = [0,1]
        for i in range(2,n):
            next = fib[i-1] + fib[i-2]
            fib.append(next)
        return fib

print(fibonacci(10))

# Function scopes: Local and Global
def say_hello():
    name = 'someone'
    print(f"Hello {name}")
    global fruits 
    # Defining variable scope into global so it can be accessed outside the function
    fruits = ['apple','banana']
    print("Inside function")
    print(fruits)

say_hello()
print(fruits)