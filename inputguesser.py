import random

a = int(input("What is your bottom speed? "))
b = int(input("What is your top speed? "))

speed = random.randint(a, b)

if speed > 80:
    print("Too fast")
elif speed < 60:
    print("Too slow")
else:
    print("Acceptable speed")