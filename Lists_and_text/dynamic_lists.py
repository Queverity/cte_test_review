# CB 1st Dynamic Lists

word_list = []
char_list = []
num_list = [1,2,3,4,5]

print("WORD LIST\n")

print(f"Empty word list: {word_list}\n")
word_list.append("Word") # This will append the word "Word" to the end of this list.
print(f"Updated word list (.append): {word_list}\n")

print("NUM LIST\n")

print(f"Orgininal num list: {num_list}\n")
num_list.insert(3,6) # This will insert the number 6 at index 3 in the list, which is the current spot of the number 4.
print(f"Updated num list (.insert): {num_list}\n")

print("CHAR LIST\n")

print(f"Orginal char list: {char_list}\n")
char_list.append("a")
char_list.append ("b")
char_list.append("c")
print(f"Char list with characters (.append): {char_list}\n")
char_list.pop(2) # This will remove the value in the second index of this list, which is the letter C.
print(f"Updated char_list (.pop): {char_list}\n")
char_list.remove("a") # This will remove the first occurence of the value "a".
print(f"Updated char_list (.remove): {char_list}\n")

