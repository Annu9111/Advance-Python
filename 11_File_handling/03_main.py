# with open("new.txt","w") as f:
#     f.write("hello world")
    
lines = ["first line\n", "second line\n","third line\n"]
with open("11_File_handling/new.txt","w") as f:
    f.writelines(lines)

