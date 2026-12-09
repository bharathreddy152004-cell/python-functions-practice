# operators in python 
# add,sub,mul,div,equalto,percentage

# Addition operator
a = 12
b = 38

result = a + b
print("Addition of a and b is :",result)

# Subtraction operator
c = 30
d = 25

result = c - d
print("Subtraction of c and d is :",result)

# Multiplication operator

e = 10
f = 5
result = e * f

print("Multiplication of e and f is :",result)

# even or odd
num = 10 

if num % 2 == 0:
    print(num,"is an even number")
else:
    print(num,"is an odd number")


#  find the largest number among three numbers
a = 10 
b = 20
c = 30 

if a > b and a > c:
    print(a,"is the largest number")
elif b > a and b > c:
    print(b,"is the largest number")
else:
    print(c,"is the largest number")