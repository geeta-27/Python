weight=float(input("Enter the weight : "))
unit=input("Enter the Kilograms or Pounds  K|L: ")

if unit=="L":
    weight=weight*2.205
    unit="KGS"
    print(f"You're weight in Pounds : {weight} X {unit}")
elif unit=="K":
    weight=weight/2.205
    unit="LBS"
    print(f"You're weight in Kilograms : {weight} X {unit}")
else:
    print("You hit the wrong key!")