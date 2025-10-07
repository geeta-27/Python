from User_Input_and_Exercise import total

menu={"Pizza": 20.90,
      "Nachoes": 10.90,
      "Fries": 5.90,
      "Chips": 4.90,
      "Pretzel": 11.90,
      "Lemonade": 12.90,
      "Soda": 78.90,
      "Burgers": 44.90,
      "PopCorn": 66.90,
      "Chess": 45.90}
cart=[]
All_total=0

print("---------------Menu------------")
for key, value in menu.items():
    print(f"{key:10} : ${value:.2f}")
print("------------------------------")

while True:
    foods=input("Select the food items in Menu(q or Quit) : ").lower()
    if foods=="q":
        break
    elif menu.get(foods):
        cart.append(foods)
print("--------Your Order------------")
for foods in cart:
    All_total+=menu.get(foods)
    print(food, end=" ")

print()
print(f"Total is : ${All_total:.2f}")