# Loops

# while loop
from re import L


count=3
while count>0:
    print(count)
    count=count-1


count=0
while count<5:
    print(count)
    count = count+1
else:
    print(count)


count = 0
while count<5:
    print(count)
    count = count+1
    if count==3:
        break

count = 0
while count<5:
    if(count == 3):
        count+=1
        continue
    print(count)
    count=count+1

# For Loop
numbers=[0,1,2,3,4,5,6]
for number in numbers:
    print(number)

letters = "Python"
for letter in letters:
    print(letter)

for i in range(len(letters)):
    print(letters[i])

person = {
    'first_name':'Prajwal',
    'last_name':'Krishnaiah',
    'age':"Unknown",
    'country':'Ireland',
    'skills':['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address':{
        'street':'Space street',
        'zipcode':'1'
    }
}

for key in person:
    print(key)

for key, value in person.items():
    print(key, value)

number=(1,2,3,4,5,6)
for i in number:
    print(i)
    if(i==4):
        break

for i in range(11):
    print(i,'*',i,'=',i*i)
    print("")
