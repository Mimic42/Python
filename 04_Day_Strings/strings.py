#Single line comment
from cgitb import reset
from unittest import result


letter = 'P'
print(letter)
print(len(letter))
greeting = "Hello, World"
print(greeting)
print(len(greeting))
sentence = "Going through 30 days of Python"
print(sentence)

#Multiline string
multiline_string = '''Going through 30 days of Python. 
This is in turn to help me with AI engineering. 
Adding in one more line
'''
print(multiline_string)
#Another way to write string
multiline_string = """Going through 30 days of Python. 
This is in turn to help me with AI engineering. 
Adding in one more line
"""
print(multiline_string)

#Concatenation
first_name = "Prajwal"
last_name = "Krishnaiah"
space = ""
full_name = first_name + space + last_name
print(full_name)
#Checking length of a string using len() builtin function
print(len(first_name))
print(len(last_name))
print(len(first_name) > len(last_name))
print(len(full_name))

#Unpacking number
language = "Python"
a,b,c,d,e,f = language
print(a)
print(b)
print(c)
print(d)
print(e)
print(f)

#Accessing characters in strings by index
language = "Python"
first_letter = language[0]
print(first_letter)
second_letter = language[1]
print(second_letter)
last_index = len(language) - 1
last_letter = language[last_index]
print(last_letter)
#reverse order
last_letter = language[-1]
print(last_letter)
second_last_letter = language[-2]
print(second_last_letter)

#Slicing
first_three=language[0:3]
print(first_three)
last_three=language[3:6]
print(last_three)
#Another way of slicing
last_three=language[-3:]
print(last_three)

#Spliting 
pto = language[0:3:6]
print(pto) #result is pto

#Capitalize
name="prajwal"
print(name.capitalize())

#count
challenge = "thirty days of python"
print(challenge.count('y'))
print(challenge.count('y',7,14))
print(challenge.count('th'))

#endswith
print(challenge.endswith('on'))
print(challenge.endswith('ption'))

#expandtabs
print(challenge.expandtabs())
print(challenge.expandtabs(10))

#find()
print(challenge.find('y'))
print(challenge.find('th'))

#format
job='student'
country='Ireland'
sentence = 'I am {} {}. I am a {}. I live in {}.'.format(first_name, last_name, job, country)
print(sentence)

radius=10
pi=3.14
area=pi*(radius**2)
result = "The area of circle with {}{}".format(str(radius), str(area))
print(result)

#isalnum
challenge='ThirtyDaysPython'
print(challenge.isalnum())

challenge='30daysofPython'
print(challenge.isalnum())

challenge='Thirty Days Of Python'
print(challenge.isalnum())

challenge='30 Days Of Python'
print(challenge.isalnum())

#isalpha
challenge="30"
print(challenge.isalpha())

#isdecimal
challenge="thirsty days of python. Yes indeed thirsty days"
print(challenge.find('y'))
print(challenge.find('th'))

#isdigit
challenge='30'
print(challenge.isdigit())

#isdecimal
challenge='10.5'
print(challenge.isdecimal())

#islower
challenge = 'thirty days of python'
print(challenge.islower())
challenge = 'Thirty days of python'
print(challenge.islower())

#isupper
challenge = 'thirty days of python'
print(challenge.isupper())
challenge = 'THRITY DAYS OF PYTHON'
print(challenge.isupper())

#isnumeric
num='10'
print(num.isnumeric())

#join
web_tech = ['HTML', 'CSS', 'Javascript', 'React']
result = '#, '.join(web_tech)
print(result)

#strip
challenge = ' thirty days of python '
print(challenge.strip('y'))

#replace
challenge = 'thirty days of python'
print(challenge.replace('python', 'coding'))

#split
print(challenge.split())

#title
print(challenge.title())

#swapcase
print(challenge.swapcase())

#startswith
print(challenge.startswith('thirty'))