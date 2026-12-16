try:

    age = int(input("Enter age: "))

    if age >=18:
        print("Adult")
    else:
        print("Not adult")
        
except ValueError:
    print("this is a value error")

 