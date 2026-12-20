vowels = ['a','e','i','o','u']
count = 0
text = input("Enter any word/sentence:")
for a in text:
    if a in vowels:
        count += 1

print(f"There are {count} vowels in the string")

count_each = {'a':0,'e':0,'i':0,'o':0,'u':0}
for a in text:
    if a in count_each:
        count_each[a] += 1

print(count_each)