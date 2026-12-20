# We use 'def' to define a function in python
def hello(name,country):
    print(f"Hello {name} from {country}")

hello("Lumi","Teyvat")

# *args takes arbitary number of arguments(n number of positional arguments)
def add_num(*args):
    sum = 0
    for arg in args:
        sum += arg

    return sum

print(add_num(1,2,3,4,5))

# **kwargs: here, named value are stored in dictionaries
def show_kwargs(**kwargs):
    for key,val in kwargs.items():
        print(f"key:{key}, value:{val}")
# It can take different dictionary values in (key=value) pairs
show_kwargs(name='Dipesh', age=28, address='Nuwakot')
# You can name them anything
show_kwargs(subject='Python', marks=100, grade='A')