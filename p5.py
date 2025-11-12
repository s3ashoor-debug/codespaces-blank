DATA_FILE = "NV23129_W6_D1.txt"

name = input("Please enter your name: ")

with open(DATA_FILE, "w", encoding="utf-8") as file:
    file.write(name + '\n')

print("Data saved successfully to", DATA_FILE)