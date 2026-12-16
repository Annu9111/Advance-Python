def check_age(age:int):
    if age == 0:
        raise ValueError("Age cannot be negative")
    elif age >=1000:
        raise ValueError("Age is not real")
    print("Everyhting is fine")

    