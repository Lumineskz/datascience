from collections import Counter
vowel_counter = Counter()
text = 'some random text'
for char in text:
    if char in ['a','e','i','o','u']:
        vowel_counter.update(char.lower())

print(vowel_counter) # Counts each vowel and displays the amount