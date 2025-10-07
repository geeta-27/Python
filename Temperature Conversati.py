unit=input("Enter the temperature Key C|F :")
temp=int(input("Enter the current temperature : "))

if unit=="F":
    temp=(9*temp)/5+32
    print(temp)
elif unit=="C":
    temp=(temp-32)*5/9
    print(temp)
else:
    print("Enter the correct key!!")
