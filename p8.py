from pathlib import Path

DATA_FILE = "NV23129_W6_D1.txt"

try:
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        names = [line.strip() for line in file if line.strip()]

    print("Names in file:")
    for index, name in enumerate(names, start=1):
        print(f"{index}. {name}")

except FileNotFoundError:
    print("File not found. Please run Program 1 first.")
except OSError as e:
    print("An error occurred:", e)