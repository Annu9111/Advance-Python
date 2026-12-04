age = int (input("enter your age: "))

if age >=18:
    print("Adult")
else:
    print("Minor")
    
#simplest way ternary operator
status = "Adult" if age>18 else "Minor"
