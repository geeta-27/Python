# Similar to HaspMaps in java {Keys:Values} pairs

capitals={"USA": "Washington D.C",
          "India": "New Delhi",
          "China": "Beijing",
          "Russia": "Moscow",}
          # "India": "New Delhi"}--------No Duplicate key: value
# print(dir(capitals))
# print(help(capitals))

# if capitals.get("Russia"):
#     print("That capital Exists")
# else:
#     print("Capital does not Exits")


capitals.update({"Germany": "Berlin"})
# capitals.update({"USA": "Detroit"})
# capitals.pop("China")
# capitals.popitem()
# capitals.clear()
# keys=capitals.keys()
# print(keys)
# for key in capitals.keys():
#     print(key)

print()
# value=capitals.values()
# print(value)
# for value in capitals.values():
#     print(value)

# items=capitals.items()
# print(items)
for key, value in capitals.items():
    print(f"{key:8} : {value}")



print(capitals)
