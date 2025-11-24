import math
"""
subject = "cyber security"
print(len(subject))
print(subject[10])
print(subject[-1])
print(subject[0:6])
print(subject[0:])
print(subject[:9])
print(subject[:])

# escape sequences
# \", \', \\, \n

course = "Distributed \nComputing"
print(course)

# Formatted strings
first = 'Manisha'
last = 'Budal'
full = first + ' ' + last
full1 = f'{first} {last}'  # formatted string
print(full)
print(full1)
full2 = f'{len(first)} {len(last)}'  # formatted string
print(full2)

# string methods
print(subject.upper())
print(subject.title())
print(subject.strip)
print(course.find('Com'))
print(course.replace('Computing', 'Security'))
print("comp" in course)
print("comp" in course)
print("strict" not in course)


# Numbers
print(5 + 10)
print(5 - 10)
print(5 * 10)
print(5 / 10)
print(5 // 10)
print(5 % 10)
print(5 ** 10)
y = 23
z = 45.34
x = 3+5j
print(x)
print(type(x))
print(type(y))
y += 5
y = y+5
print(y)
print(round(3.856))
print(abs(-65837.334))

print(math.ceil(56.867))
print(math.floor(56.867))
print(math.sqrt(64))
print(math.pi)
print(math.e)
print(math.fabs(-45.678))

x = input("X:")
print(type(x))
y = int(x)+1
print(f"{x}, {y}")
# int(x)
# float(x)
# str(x)
# in case of boolean empty strings:"", 0, none returns false  value everything else true

print(bool("False"))
print(bool(0))

# comparison operators
print(5 == 5)
print(5 != 5)
print(5 > 5)
print(5 < 5)
print(5 >= 5)
print(5 <= 5)
print("bag" == "Bag")
print("B" <= "b")
print("a" == 3)


# conditional statement
temperature = 30
if temperature > 40:
    print("Drink lots of water😘")
    print("Its hot outside")
elif temperature < 27:
    print("The weather is really good ")
elif temperature > 15:
    print("We can go for a walk")
else:
    print("We will stay at home")
print("Done")
"""

# Logical operatore

high_income = True
good_credit = False
student = True

if high_income or good_credit:
    print("U r eligible for loan")
else:
    print("u r not eligible for loan")

if not student:
    print(" u r eligible")
else:
    print("not elligible")


if (high_income or good_credit) and not student:
    print("U r eligible for loan")
else:
    print("u r not eligible for loan")
