
count= 50
while (count>=0):
    print(count)
    count -=1

print("Done with the previous program.")

count= 50
while (count >=0):
    print(count)
    count = count-1

print("Done with the previous program.")

x= int(input("Enter the number here: "))
while (x <=200):
    x= int(input("Enter the number here: "))
    print(x)

print("Done with the previous program.")
i= int(input("Enter the number here: "))
while (i <=200):
    i= int(input("Enter the number here: "))
    print(i)

print("Done with the previous program.")

count=10
while (count>0):
    print(count)
    count= count+1
    if count== 100:
        break

print("Done with the previous program.")

count=10
while (count>0):
    print(count)
    count= count-1
print("Done with the previous program.")

for i in range(1,21):
    print(f" 74 X {i} = {74*i}")

for i in range(1,21):
    print(f" 74 X {i} = {74*i}")
    if i== 15:
        break

for i in range(1,21):
    print(f" 745 X {i} = {745*i}")
    if i== 15:
        print("This is something special.")

print("Done with the previous program.")

a= 74
b= 85
gmean1= (a*b)/(a+b)
print(f"the geometric mean is {gmean1}.")

c= 96
d= 41
gmean2= (c*d)/(c+d)
print(f"the geometric mean is {gmean2}.")

def calculategmean(a,b):
    mean= (a*b)/(a+b)
    print(f"Geometric mean is {mean}.")

calculategmean(74,256)
print("Done with the previous program.")

calculategmean(741,852)
print("Done with the previous programs.")

c= 745
d= 965
calculategmean(c,d)
print("Done with the previous program.")

a= 7452
b=9632
if (a>b):
    print("First number is greater.")
else:
    print("Second number is greater.")

def isgreater(a,b):
    if (a>b):
        print("First number is greater.")
    else:
        print("Second number is greater.")

isgreater(412,632)
print("Done with the previous program.")

def issmaller(a,b):
    pass

c= 7458
d=9658
if (c<d):
    print("c is less than d.")
else:
    print("d is less than c.")

print("Done with the previous program.")

num= float(input("Enter the number here: "))

print(f"Square root of {num} is {num**0.5}.")

import math
print(f"Square root of {num} is {math.sqrt(num)}.")

a=745
b=965
average= (a+b)/2
print(f"Average of {a} and {b} is {average}")

c= 7452
d=9635
e=74589
average= (a+b+c)/3
print(f"Average of {c,d,e} is {average}.")

def average(a,b):
    print(f"The average of {a,b} is {(a+b)/2}.")

average(82365,74589)
print("Done with the previous program.")
average(78965,12365)
print("Done with the previous program.")

def average(a,b,c):
    average= (a+b+c)/3
    print(f"The average of {a,b,c} is {average}.")

average(741,852,963)
print("Done with the previous program.")
average(789,456,123)
print("Done with the previous program.")

def name(**name):
    print(type(name))
    print(f"Hello, {name["fname"],name["mname"],name["lname"]}")

name(mname= "Buchanan", lname= "Barnes", fname= "Amy")
print("Done with the previous program.")

def average(*numbers):
    print(type(numbers))
    sum=0
    for i in numbers:
        sum= sum+i
        print(f"Average is : {sum/len(numbers)}.")

average(74,85,96,45,65,32,25,69,58,47,55,66,99,745,523,589)
print("Done with the previous program.")

def avg(*numbers):
    print(type(numbers))
    sum=0
    for i in numbers:
        sum= sum+i
    return sum/len(numbers)

avg(741,852,963,321,654,978,789,456,123,203,650,740)
print("Done with the previous programs.")

i=0
while True:
    print(i)
    i= i+1
    if (i%100==0):
        break

print("Done with the previous program.")

marks= [74,85,96,63,41,52,45,12,66,88,77,44,99,11,56,656,523,541,745,236]
print(marks)
print(f"Length of marks: {len(marks)}.")
print(marks[4])
print(marks[8])
print(marks[2])
print(marks[0])
print(marks[3])
print(marks[10])
print(marks[7])
print(marks[6])
print(marks[5])
print(marks[11])
print(marks[16])
print(marks[1])
print(marks[-10])
print(marks[-16:-2])
print(f"Done with the previous program.")

colors= ["Orange","Pink","Black","Blue","Green","Yellow","White"]
print(colors)
print("Done with the previous program.")
for i in colors:
    print(i)
    for x in i:
        print(x)

print("Done with the previous program.")

if "74" in marks:
    print("Yes")
else:
    print("No")

if "Green" in colors:
    print("Yes")
else:
    print("no")

print("Done with the previous program.")

lst= [i*i for i in range(20)]
print(lst)

for i in lst:
    print(i)

lst1= [i*i for i in range(20) if i%2==0]
print(lst1)
print("Done with the previous program.")

l= [74,85,69,14,56,36,41,55,66,44,89,75,94,62,31]
print(l)
l.append(741)
print(l)
print("Done with the previous program.")

l= [74,85,69,14,56,36,41,55,66,44,89,75,94,62,31]
print(l)
l.sort()
print(l)
print("Done with the previous program.")

l= [74,85,69,14,56,36,41,55,66,44,89,75,94,62,31]
print(l)
l.sort(reverse=True)
print(l)
print("Done with the previous program.")

l= [74,85,69,14,56,36,41,55,66,44,89,75,94,62,31]
print(l)
print(f"Index of 14 is {l.index(14)}")
print(l)
print("Done with the previous program.")

l= [74,85,69,14,56,36,41,55,66,66,66,66,66,66,66,66,66,66,66,44,89,75,94,62,31]
print(l)
print(f"count of 66 is {l.count(66)}")
print(l)
print("Done with the previous program.")

l= [74,85,69,14,56,36,41,55,66,66,66,66,66,66,66,66,66,66,66,44,89,75,94,62,31]
print(l)
m= l.copy()
m[0]=0
print(m)
print("Done with the previous program.")

l= [74,85,69,14,56,36,41,55,66,66,66,66,66,66,66,66,66,66,66,44,89,75,94,62,31]
print(l)
m= l.copy()
m[0]=20
l.insert(10,7458)
m= [7412,8532,8569,4785,2514,3620]
k= l+m
print(k)
print("Done with the previous program.")

l= [74,85,69,14,56,36,41,55,66,66,66,66,66,66,66,66,66,66,66,44,89,75,94,62,31]
print(l)
l.extend(m)
print(l)
print("Done with the previous program.")


