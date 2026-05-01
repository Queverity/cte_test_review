# CB 1st Static Lists

num_list = [5,3,4,1,2]
char_list = ["a","b","c","d","e"]
word_list = ["dog","screwdriver","banana","bicycle","word"]

print(f"Second index of num_list: {num_list[2]}\n") # Since the list has not been edited, this will print 4.
print(f"Fourth index of char_list: {char_list[4]}\n") # Since the list has not been edited, this will print e.

print(f"Unsorted num list: {num_list}\n")
num_list.sort() # This will sort the list from greatest to least.
print(f"Sorted num list: {num_list}\n")

print(f"Unsorted word list: {word_list}\n")
word_list.sort() # This will sort the list alphabetically.
print(f"Sorted word list: {word_list}\n")

print("Num list:")
for num in num_list:
    print(num)

print("\n")

print("Word list:")
for word in word_list:
    print(word)

