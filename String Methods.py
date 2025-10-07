# name= input("Enter your name")
# phone_no=input("Enter your number")
#
# length=len(name)
# index=name.find(" ")
# name= name.capitalize()
# name=name.upper()
# name= name.lower()
# res=name.isdigit()
# res=name.isalpha()
# res=phone_no.count(" ")
# phone_no=phone_no.replace("-", "")
# # print(length)
# # print(index)
# print(name)


username=input("Enter your name ")
if len(username)>12:
    print("Your name can't be more than 12 characters")
elif not username.find(" ")==-1:
    print("Your username can't contain spaces")
elif not username.isalpha():
    print("Your name can't contain digits")
else:
    print("Your Welcome")