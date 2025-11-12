import os
file=open("NV23129_W6_D1.txt","r")
lines = file.readlines()
names =[]
for line in lines:
    names.append(line.strip())
print("names in file:", names)
file.close()