f = open("11_File_handling/02_main.txt", "r")
content = f.read()
print(content)
f.close()


with open("11_File_handling/02_main.txt", "r") as f:
    content = f.read()
    print(content)

