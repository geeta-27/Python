# def happy_birthday():
#     print("Happy Birthday to you")
#     print("Your too old")
#     print("Happy birthday too you")
#
# happy_birthday()
# happy_birthday()
# happy_birthday()

# def happy_birthday(name, age):
#     print(f"Happy Birthday to {name}")
#     print(f"Your {age} is to old!")
#     print("Happy birthday too you")
#
# happy_birthday("Bro",20)
# happy_birthday("Munna",10)
# happy_birthday("Geeta", 18)
# happy_birthday("Prasanna", 19)

# def display_invoice(user_name, amount, due_date):
#     print(f"Hello {user_name} your amount {amount} is due {due_date}")
#
# display_invoice("Bro", 1000, "10/2020")


def add(x,y):
    z=x+y
    return z
def sub(x,y):
    z=x-y
    return z
def mul(x,y):
    z=x*y
    return z
def div(x,y):
    z=x/y
    return z
def mod(x,y):
    z=x%y
    return z

print(1+2)
print(1-2)
print(1*2)
print(1/2)
print(1%2)

def create_name(first, last):
    first=first.capitalize()
    last=last.capitalize()
    return first+" "+last
full_name=create_name("bro", "code")
print(full_name)