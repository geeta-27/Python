# name=input("Enter your name : ")
#
# while name=="":
#     print("You did not enter the name!")
#     name = input("Enter your name : ")
# print(f"Your name is {name}")
from traceback import print_tb

# age =int(input("Enter your age : "))

# while age<0:
#     print("Age can't be negative")
#     age = int(input("Enter your age : "))
# print(f"Your age is {age}")


# food=input("Enter you food order (Q to quit): ")
#
# while not food=="Q":
#     print(f"You like to order : {food}")
#     food=input("Enter you food order (Q to quit): ")
# print("You should pick something")

num=int(input("Enter the number between 1-10: "))

while num<0 or num>10:
    print(f"{num} is not valid")
    num=int(input("Enter the number between 1-10: "))
print(f"You picked the number : {num}")