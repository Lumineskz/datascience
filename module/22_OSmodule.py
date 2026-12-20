import os

# print(os.listdir()) # Lists files in current directory
# os.mkdir('new_folder101') # Creates new folder 
stats = os.stat("21_random.py")
# print(stats) # Info on the file
# print(os.cwd) # Prints current working directory
print(os.environ['COMSPEC'])