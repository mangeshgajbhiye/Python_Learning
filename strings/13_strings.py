# Quotes Inside Quotes

print("It's alright")
print("He is called 'Johnny'")
print('He is called "Johnny"')

# Strings are arrays
# Square brackets can be used to access elements of the string.
# Get the character at position 1 (remember that the first character has the position 0):

a="Hello, World"
print(a[1])

# Since strings are arrays, we can loop through the characters in a string, with a for loop.

for a in "banana":
    print(a)

# String length
a="Python"
print(len(a))

# To check if a certain phrase or character is present in a string, we can use the keyword in.
txt="The best thing in life are free!"
print("free" in txt)

# Print only if "free" is present
if "free" in txt:
    print("Yes, free is present")

# Check if Not
print("expensive" not in txt)
