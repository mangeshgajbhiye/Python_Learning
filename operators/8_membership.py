# Membership operators are used to test if a sequence is presented in an object:
# in --> Returns True if a sequence with the specified value is present in the object
# not in --> Returns True if a sequence with the specified value is not present in the object

fruits = ["apple", "banana", "cherry"]

print("apple" in fruits)

print("pineapple" not in fruits) 

# Membership operator also work in strings

text = "Hello World"

print("H" in text)
print("hello" in text)
print("z" not in text)