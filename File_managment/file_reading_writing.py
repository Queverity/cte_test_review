# CB 1st Reading and Writing to Files

import csv

print("READING FROM FILES (Using with open, file.read, DictReader for CSVs)")

with open("File_managment//example_text.txt",mode="r") as text_file:
    text_content = text_file.read()
    print(f"Content in example_text.txt: {text_content}")


with open("File_managment//example_csv.csv",mode="r") as csv_file:
    fieldnames = ['name','grade','class']
    reader = csv.DictReader(csv_file,fieldnames)

    csv_content = []

    for i in reader:
        csv_content.append(i)

    print("Content in example_csv.csv:")
    for i in csv_content:
        print(i)

print("WRITING TO FILES (Using with open, file.write, DictWriter for CSVs), mode is 'w+'")
with open("File_managment//example_text.txt",mode="a+") as text_file:
    text_file.write("\nThis is a new string added to the text file.")

with open("File_managment//example_csv.csv",mode="a+") as csv_file:
    fieldnames = ['name','grade','class']
    new_student = {'name':'Chad','grade':'2nd','class':'Geology'}

    writer = csv.DictWriter(csv_file,fieldnames)

    writer.writerow(new_student)

with open("File_managment//example_text.txt",mode="r") as text_file:
    text_content = text_file.read()
    print(f"Updated content in example_text.txt: {text_content}")


with open("File_managment//example_csv.csv",mode="r") as csv_file:
    fieldnames = ['name','grade','class']
    reader = csv.DictReader(csv_file,fieldnames)

    csv_content = []

    for i in reader:
        csv_content.append(i)

    print("Updated content in example_csv.csv:")
    for i in csv_content:
        print(i)

print("Note: All of this includes opening and closing files.")

    





