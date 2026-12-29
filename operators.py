##operators
#Arathmetic operators
#Assignment operators
#Comparision operators
# Logical operators

#Arthmethic Operator
from sqlalchemy import Operators


a = 10
b = 3

print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b) # Modulus give reminder
print(a//b) # Float division Roundeof closest number
print(a**2)

#Assignment Operator
a = 20 
a+= 10 # a = a +10
print(a)
# In the place of + you can do -, * , / , // , % ,

#Comparision Operator
a = int(input("Enter number"))
b = int(input("Enter Second number"))

print(f"First number is {a} \nsecond number is {b}")

print(a==b) # Equal to
print(a<b) # Less then
print(a>b) # Grater then
print(a<=b) # less or Equal to
print(a>=b) # Greater or Equal to
print(a!=b) # Not Equal to 

#Logical Operators
age = int(input("Enter age"))
salary = int(input("Enter Salary"))

print(f"Age  {age} \nSalary {salary}")

print(age >= 18 and salary >= 30000)
print(age > 18 or salary >= 30000)
print(not(age>=18)) # Not change Ture to False or False or True
