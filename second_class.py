#Python slicing
a = "Community"
print(a[2:5])

#uppercase
f = "Mango"
print(f.upper())

#concatenation in python
w = "Benue"
x = "State"
y = w + " " + x
print(y)

#newline
g = "Benue State \n Government"
print(g.upper())

#using int
x = 5
y = 10.5
z = x + y
print(z)

#classwork
''' 
Declare 5 Variables with one output 
and display " John was born in 
the year 1990, he is 32 years old
'''
name = "John"
year = 1992
age = 32
x = "years old"
display = name + " was born in ", year, "he is ", age,  x
print(display)
print(name,"was born in the year", year, "he is ", age, "years old" )

#python arithmetic operators

#addition
a = 5
b =10
print(a + b)

#subtraction
print(a - b)

#multiplication
print(a * b)

# division
print(a / b)

#modulus
print(a % b)

#exponention
print(a ** b)

#input prompt
x = int(input("Enter a first number: "))
y = int(input("Enter a second number: "))
z = int(input("Enter a third number: "))
print(x + y + z)


#calculator
print("Welcome to our calculator. \n We useit Arithmetics operation")
print("Instruction: Enter only numeric")

a = int(input("Enter a first number: "))
b = int(input("Enter a second number: "))
c = a + b
d = a * c
print(d)

#Class work two
"""
If Blessing was born in 1988 write a 
code with four variable to output her 
Current age now. 
"""

print("Print Blessing current age now ")
from datetime import  date

#declare variables
name = "Blessing"
birth_year = 1988
current_year = date.today().year
age = current_year - birth_year
print("Blessing is ", age, "years old")


#interactive
print("pirnt current age")
name = input("enter name: ")
year_of_birth = int(input("enter birth year: "))
current_yr = int(input("enter current year: "))
display_current_year = current_yr - year_of_birth
print(name, "current age is", display_current_year)

# #Assignment operator
# v = 55
# print(v)
#
# #+=
# x= 4
# x =x+2
# print(x)
# print(x)
#*=
#/=
#**=

#Comparison operator
#==

# #conditional statement

print("This is assignment for assignment and comparison operator")
x = int(input("enter number: "))
if x == 10:
    print("correct answer")
else:
    print("incorrect answer")


#Class work three
"""
If Blessing was born in 1988 write a 
code with one variable (Using Input)  to output her 
Current age now and if her age is not 37, Blessing 
should said "please that is not me age Be careful" but if 
her age is 37 Blessing should said " You are Correct, 
Thank you"
"""

print("This class work is for assignment and comparison operator")
blessing_age = 37
name = input("enter her name: ")
age = int(input("enter age: "))
if(age != blessing_age):
    print("please that is not my age be careful")
else:
    print("you are correct. Thank you")

#more on comparisons
#>=
#!=
#<=

#Assignment One
"""
Assignment one: Develop  10 CBT questions, that once you answer, it should 
tell you Correct or Wrong and add up you Total Score. 
Operators to use are:- =, ==, +=, !=, >, <, %, **, +, -, *
"""
