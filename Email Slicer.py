email=input("Enter your email address : ")
index=email.index("@")
Username=email[:index]
domain=email[index+1:]
print(f"Username is : {Username} and domain is : {domain}")