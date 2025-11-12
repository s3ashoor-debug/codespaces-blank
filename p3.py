import os

filename="NV23129_W6_D1.txt"

if os.path.exists(filename):
    file=open(filename, "a")
    print("the file exists")
else:
    file=open(filename, "w")
    print("the file doesnt exists")

text = input("Please a new name: ")
file.write(text + '\n')
file.close()