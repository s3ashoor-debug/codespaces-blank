text = input("Please enter your name: ")
file=open("NV23129_W6_D1.txt", "w")
file.write(text + '\n')
file.close()