age=int(input("Enter your age :"))

if age>=100:
    print("You are too old to Sign Up!")
elif age>=18 & age<=100:
    print(f"You are Signed up! {age}")
elif age<0:
    print("You are not Born yet!!")
else:
    print("You are not Signed Up!")