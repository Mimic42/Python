# A function is a reusable block of code or programming statements designed to perform a certain task

from audioop import add


def full_name():
    first_name="Prajwal"
    last_name="Krishnaiah"
    space=" "
    full_name=first_name+space+last_name
    print(full_name)

full_name()

def add_two_numbers():
    num_one=1
    num_two=2
    total=num_one+num_two
    print(total)

add_two_numbers()

def full_name():
    first_name="Prajwal"
    last_name="Krishnaiah"
    space=" "
    name=first_name+space+last_name
    return name

print(full_name())

def add_two_numbers():
    num_one=1
    num_two=2
    total=num_one+num_two
    return total

print(add_two_numbers())

# With parameters
def greeting(name):
    message=name+", Welcome"
    return message

print(greeting("Prajwal"))

def add_ten(num):
    number=num+10;
    return number

print(add_ten(10))

def square_num(a):
    num=a*a
    return num
print(square_num(2))

def area_of_circle(r):
    PI=3.14
    area=PI*r**2
    return area
print(area_of_circle(2))

def sum_of_num(n):
    total=0
    for i in range(n+1):
        total=total+i
    return total
print(sum_of_num(10))

