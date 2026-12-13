#pass by value

def add(x):
    x=x+2
    return x

num= 34
print(add(num))
print(num)

#-------------------------------------------

#pass by referance

def append(x):
    x.append(34)
    return x

lst = [2,3,4,5,6]
print(append(lst))
print(lst)
