with open("11_File_handling/02_main.txt", "r") as f:
    line1 = f.readline()
    print(line1.strip())
    
with open("11_File_handling/02_main.txt", "r") as f:
    lines = f.readlines()
    print(lines)

