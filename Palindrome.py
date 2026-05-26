#Palindrome

text = input("Enter a word or sentence: ")

# remove spaces and convert to lowercase
new_text = ""

for char in text:
    if char != " ":
        new_text = new_text + char.lower()

# reverse the string
reverse = new_text[::-1]

# check palindrome
if new_text == reverse:
    print("Palindrome")
else:
    print("Not Palindrome")
