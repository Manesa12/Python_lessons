"""
for x in range(1, 11):
    if x % 2 == 0:
        print(x)
print("We have 5 even numbers")




def greet(name, surname):
    print("Heyy! How are you")
    print(f"Hello {name} {surname}!! Welcome to Python Programming")


greet("Manisha", "Budal")

def add(x, y):
    return x+y


result = add(55, 72)
print(result)
"""


def increment(number, by):
    return number + by


print(increment(5, 3))
print(increment(5, by=2))
