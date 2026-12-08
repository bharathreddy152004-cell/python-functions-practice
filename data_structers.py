#list can change values 
employees = ["jhon,groos,draid,susan,chiango"]

print(employees)


list1 = [1,2,3,4,5]

print(list1)

#tuple cant change values

fruits = ("apple","Mango","grapes","orange")

print(fruits)
print(fruits[0])
print(fruits[1])
print(fruits[2])
print(fruits[3])

#set- dont allow duplicate values

numbers = {10,20,30,40,50,}

print(numbers)

numbers.add(30)

print(numbers)

numbers.remove(40)

print(numbers)

#dictionary it stores data  in a key value pair

student = {
    "name":"Bharath",
    "age":22,
    "course":"Python"
}

print(student)

print(student["name"])

student["age"] = 23

student["city"]  = "Banglore"

print(student)
