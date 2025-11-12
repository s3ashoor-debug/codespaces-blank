from pathlib import Path

DATA_FILE = "NV23129_W6_D1.txt"

action = "Appended" if Path(DATA_FILE).exists() else "Created"

with open(DATA_FILE, "a" if action == "Appended" else "w", encoding="utf-8") as file:
    new_name = input("Please enter a new name: ")
    file.write(new_name + '\n')

print(f"The file has been {action} with the name: {new_name}")