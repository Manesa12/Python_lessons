# chaining comparison operator

age = 45
if 25 <= age <= 60:
    print("u r Eligible.. Congrats!!")

    # Loops
    for number in range(5):
        print("Hello!! How r u doin", number+1, (number+1)*".")
    for number in range(3, 6):
        print("Hello!! I am Excellent", number, (number)*".")


# For else
success = False
for number in range(3):
    print("Good")
    if success:  # if success == True:
        print("Successful")
        break
    else:
        print("Unsuccessful")

# Nested Loops
for i in range(3):
    for j in range(2):
        print(f"({i},{j})")
    

# Iterables
# range, string,
for item in "Python":
    print(item)
print(type(range(5)))
print(type("Python"))

for name in ["Harry", "Ron", "Malfoy", "Hermione", "Ginny"]:
    print(name)

# While loop
count = 0
while count < 5:
    print("Count:", count)
    count += 1

command = ""
while command != "quit":
    command = input("Enter a command (type 'quit' to exit): ")
    print("You entered:", command)
