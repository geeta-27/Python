foods=[]
prices=[]
Grand_total=0

while True:
    food=input("Enter a food to buy (Q/q to Quit) ")
    if food.lower()=="q":
        break
    else:
        price=float(input(f"Enter the price of {food}: $"))
        foods.append(food)
        prices.append(price)

print("---------Your Cart-------")
print()
for i in foods:
    print(i)

print(f"Your total is: ${Grand_total}")