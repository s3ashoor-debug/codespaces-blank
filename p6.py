DATA_FILE = "NV23129_W6_D1.txt"

try:
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        name = file.read().strip()
    print("Hello", name, "welcome to file handling in Python.")

except FileNotFoundError:
    print("File not found. Please run Program 1 first.")
except OSError as e:
    print("An error occurred:", e)