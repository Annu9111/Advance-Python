def square(n):
    return n*n
n=3
square(n)

#lambda function

b = lambda n: n*n
print(b(4))

age = 34
ans = lambda age:True if age>18 else False
print(ans(age))