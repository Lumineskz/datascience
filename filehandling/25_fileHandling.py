# open(), read(), write()
f = open('C:/Users/Lumi/Documents/DataScience/filehandling/text_01.txt', 'r')
content = f.read()
f.close()

# Counting vowels from file:
fv = open('C:/Users/Lumi/Documents/DataScience/filehandling/vowels.txt','r')
fv_content = fv.read()

vowel_dict = {
    'a':0,
    'e':0,
    'i':0,
    'o':0,
    'u':0
}
for char in fv_content:
    if char in vowel_dict:
        vowel_dict[char] += 1

print(vowel_dict)


# fwrite():
fw = open('C:/Users/Lumi/Documents/DataScience/filehandling/new_text.txt','w')
fw.write("Hello World!")
# fw.write('\nSecond line') # over writes the written content

# Close any previously opened file handle before reopening or reading
fw.close()

# Open new_text.txt in append mode ('a') so new text is added at the end without wiping existing content
fw = open('C:/Users/Lumi/Documents/DataScience/filehandling/new_text.txt', 'a')
fw.write('\nSecond line')  # Start with \n to move to a new line; avoid an extra space after \n unless intended
fw.close()  # Flush buffers and close the file so changes are saved and visible when read next

# Open new_text.txt in read mode ('r') using 'with' so it closes automatically; bind the file object to 'f'
with open('C:/Users/Lumi/Documents/DataScience/filehandling/new_text.txt', 'r') as f:
    content = f.read()  # Read the entire file contents into a string
    print(content)  # Display the contents in the console

# List of lines to write (writelines does not add '\n' automatically, so each string includes its own '\n')
write_content = ['first line \n', 'second line \n', 'third line \n']
# Open next_file.txt in write mode ('w') (creates the file or overwrites it if it already exists)
with open('C:/Users/Lumi/Documents/DataScience/filehandling/next_file.txt', 'w') as f:
    f.writelines(write_content)  # Write all strings from the list into the file

