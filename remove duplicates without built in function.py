#Remove Duplicates Without Built In Function

list1 = [1, 2, 2, 3, 4, 4, 5]

result = []

for i in list1:
    found = False

    for j in result:
        if i == j:
            found = True
            break

    if found == False:
        result.append(i)

print("Original List :", list1)
print("After Removing Duplicates :", result)
