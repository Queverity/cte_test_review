# CB 1st String Operations

string_one = "screwdriver"
string_two = "soup"
string_three = "screwdriver"
string_four = "word"
string_five = "bicycle"
string_six = "DOG"

print(f"String one: {string_one}")
print(f"String two: {string_two}")
print(f"String three: {string_three}")
print(f"String four: {string_four}")
print(f"String five: {string_five}")
print(f"String six: {string_six}\n")


print("Comparing Strings")
if string_one == string_three:
    print(f"String one ({string_one}) is equal to string three ({string_three}). (Using == comparison)\n")


print("Length of Strings")
print(f"Length of string_one: {len(string_one)}")
print(f"Length of string_two: {len(string_two)}\n")

print("Combining Strings")
print(f"String one combined with string three: {string_one + string_three}\n")

print("Finding Substrings")
print(f"The first occurence of the value 'i' in string five is at index: {string_five.find("i")}")
print(f"The first occurence of the value 's' in string one is at index: {string_one.find("s")}\n")

print("String Formatting")
print(f"string_one.capitalize(): {string_one.capitalize()}")
print(f"string_two.upper(): {string_two.upper()}")
print(f"string_six.lower(): {string_six.lower()}\n")

print("String Slicing")
print(f"String_one with the word 'cat' sliced in: {string_one[:5] + 'cat' + string_one[5:]}")






