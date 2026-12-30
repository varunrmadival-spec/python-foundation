#Looping
#Executing a block of code repeatedly until condition is satisfied or sequence is done

#For loop
#iterating over a sequence of elemnrts (list, String, tuple, dict, set)

## Syntex 

# for variable in sequence: 
    #statement 

# variable -> Refers to current element 

lst = [10,20,30,40,50]

for i in lst:
    print(i)

output:10
20
30
40
50

    
tp=(10,20,30,40,50)

for i in tp:
    print(i * 10)
    
output:100
200
300
400
500
    
name = "Hello Python"
for i in name:
    print(i)

#output
#H
#e
#l
#l
#o

#p
#y
#t
#h
#o
#n
    
    
dic = {
    'Name':'Momo',
    'Age':23
}

for i in dic:
    print(i) 
    
#output
#Name
#Age   
    
for key,value in dic.items():
    print(key,value)

output
#Name Momo
#Age 23
 
        
# Range (Start,End,Stop)
for i in range(5):
    print(i)
    
output:0
1
2
3
4
    
for i in range(5,51,5):
    print(i)
    
output:5
10
15
20
25
30
35
40
45
50
 
    
# print even no. using range (2-10)
for i in range(2,11,2):
    print(i)
    
output:2
4
6
8
10
   
total = 0
for i in range(5):
    total = total + i
    print(total) 
    
output:0
1
3
6
10
        
#Loop control statemnts  
#break (Exits out of loop/terminates loop)
#continue (skip that current iteration )

for i in range(1,11):
    if i == 5:
        break
    print(i)
    
output:1
2
3
4

for i in range(5):
    if i == 3:
        continue
    print(i)
    
output:0
1
2
4

for i in range(1,11):
    if i == 3:
        continue
    if i == 8:
        break
    print(i)
    
output:1
2
4
5
6
7

#While Loop
#Execute a block of code as long as the condtion is true
# while condition:
    # statemnt
    
i = 1

while i <=5:
    print(i)
    i = i+1
    
output:1
2
3
4
5

i = 2

while i <=11:
    print(i)
    i = i + 2

output:2
4
6
8
10

i = 2
total_sum = 0

while i <=11:
    print(i)
    total_sum+=i
    i+=2

print(f"total sum is : {total_sum}") 

output:2
4
6
8
10
#total sum is: 30

# total and sum of digits

num = int(input("Enter the number "))

total = 0

while num > 0:
    digit = num % 10 
    total = digit + total
    num = num // 10   # Flore Division retuen round of value

print(total)


# Product of digits

num = int(input("Enter the number "))

product = 1

while num > 0:
    digit = num % 10 
    product = digit * product
    num = num // 10   # Flore Division retuen round of value

print(product)

output: 120

# Palindrome ->  (121,madam,)

num = int(input("Enter number"))

orignal = num
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num//=10

if orignal == reverse:
    print(f"{orignal} is Palindrome")
else:
    print(f"{orignal} is not a Palindrome")
    
output
#121 is palindrome

# do by self for string


txt = input("Enter the string")
reverse = ''

for ch in txt:
    reverse = ch + reverse

if txt == reverse:
    print("Palendrome")
else:
    print("Not a Palendrone")
    
output
#palindrome

# Factorial

num = int(input("Enter a number"))

fact = 1 
i = 1 
while i <= num:
    fact = fact * i
    i = i + 1
print(fact)

output:6

# do by using for loop
num = int(input("Enter a number: "))

fact = 1

for i in range(1, num + 1):
    fact = fact * i

print(fact)

output:6

# nested for loop
# for variable in range:
    # for varibale in range:
        # inner body
for i in range(1,4):
    for j in range (1,3):
        print(i,j)
        
output
# 1 1
# 1 2
# 2 1
# 2 2
# 3 1
# 3 2

 # print the * patern 

for i in range(1,6):
    for j in range(i):
        print("*", end=" ")
    print()
    
output
#*
#* *
#* * *
#* * * *
#* * * * *

# Reverse * pattern

for i in range(5, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()
    
output
#* * * * *
#* * * *
#* * *
#* *
#*
 
 # Fibonoci series -> 0,1,1,2,3,5,8,13

num = int(input("Enter the num of terms: "))

a,b = 0,1
if num < 0:
    print("Enter a \"+ve\" number")
else:
    for i in range(num):
        print(a,end=" ")
        a,b=b,b+a 
        
output
#0 1 1 2 3 5 8 13


    