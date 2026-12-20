# Benefits of built-in modules
# Reduces the need to search and install third-party libraries for common task
# Saves development time

# Some popular modules include:
# math: math.sqrt, math.sin, etc
# random

import math as m # When you import using 'as' it works like a variable name for this

n = 25
print(m.sqrt(n))
print(m.sin(60))
print(m.log(100,10)) # Log 100 base 10 is 2 since 10^'2' is 100
print(m.pi)

r = int(input("Enter radius:"))
print(f"Area is {(m.pi)*r*r}")