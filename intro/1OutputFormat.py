a=10
b=20

#str format
res = "The sum of {} and {} is {}".format(a,b,a+b)
res_v1 = "The sum of {1} and {0} is {2}".format(a,b,a+b)

print(res)
print(res_v1)

result = f"The sum of {a} and {b} is {a+b}"
print(result)