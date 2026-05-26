#Longest Sub String

string = input("Enter a string: ")

longest = ""
current = ""

for char in string:
    if char not in current:
        current = current + char
    else:
        if len(current) > len(longest):
            longest = current

        index = current.index(char)
        current = current[index + 1:] + char

if len(current) > len(longest):
    longest = current

print("Longest substring:", longest)
print("Length:", len(longest))
