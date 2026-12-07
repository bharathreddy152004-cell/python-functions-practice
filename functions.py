def greet():                  #function defination
    print("Hello Bharath")    #function body

greet()                       #function call


def add(a,b):
    return a+b

result = add(8,12)
print(result)


def subtract(a,b):
    return a-b

result = subtract(10,8)
print(result)


def multiply(a,b):
    return a*b
result = multiply(5,6)
print(result)

#func in func is nested function
def outer():
    print("Bharath")
    def inner():
        print("chintu")
        inner()

outer()

#parameters add arguments

def func(a,b,c):
    print("This is function",a,b,c)

func(1,2,3)   

#single parameter multiple arguments

def func(*a): #single star is orbitary arguments
  print("this is function",a)

func(1,2,3)

#keyword arguments

def func(**a):
    print("this is function",a)

func(a=10,b=20,c=30) 







        
