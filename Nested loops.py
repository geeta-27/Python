# for i in range(3):
#     for j in range(1,11):
#         print(j, end="")
#     print()


Symbol=input("Enter the Symbol : ")
rows=int(input("Enter the no, of rows : "))
columns=int(input("Enter the no, of colums : "))

for x in range(rows):
    for y in range(columns):
        print(Symbol,end="  ")
    print()