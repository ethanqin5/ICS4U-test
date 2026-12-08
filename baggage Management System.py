totalsignups = 0
again = 0
while again == "y":
    again = input(">")
name = input("Enter your name: ")
ticket = input("Enter your ticket class: ")
weight = int(input("Enter your baggage weight: "))
bags = int(input("Additional bags: "))
membership = input("Enter your membership status (y/n): ")

charge = 0
if ticket == "Economy":
    if weight <= 23:
        charge = 0
    elif weight > 23:
        charge = (weight - 23) * 15
elif weight > 50:
    print("baggage rejected.")
elif weight < 0:
    print("invalid input.")

if ticket == "Business":
    if weight <= 32:
        charge = 0
    elif weight > 32:
        charge = (weight - 32) * 15
elif weight > 50:
    print("baggage rejected.")
elif weight < 0:
    print("invalid input.")

if ticket == "First Class":
    if weight <= 40:
        charge = 0
    elif weight > 40:
        charge = (weight - 40) * 15
elif weight > 50:
    print("baggage rejected.")
elif weight < 0:
    print("invalid input.")
totalcharge = charge

if bags >= 1:
        addcharge = 50 * bags


totalcharge = charge + addcharge

if membership == "y":
    discount = totalcharge * 0.85
    totalcharge = discount

else:
    totalcharge = totalcharge
totalsignups += 1

print("name:", name)
print("ticket:", ticket)
print("weight:", weight)
print("bags:", bags)
print("membership:", membership)
if weight < 0:
    print("no charges applied due to negative weight.")
elif weight <= 50:
     print("regular baggage charge:", charge)
     print("additional bags charge:", addcharge)
     print("applied discount:", discount)
     print("total:", totalcharge)
else:
    print("no charges applied due to negative weight.")

print(input("would you like to start over?(y/n):"))
