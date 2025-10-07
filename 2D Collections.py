groceries=[["apple", "orange", "banana", "coconut"],
           ["celery", "carrots","potatoes"],
           ["chicken", "fish", "turkey"]]

for i in groceries:
    for j in i:
        print(j, end=" ")
    print()