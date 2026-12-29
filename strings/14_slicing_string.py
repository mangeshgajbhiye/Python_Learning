# Specify the start index and the end index, separated by a colon, to return a part of the string.
b="Hello,World"
print(b[2:5])

# Slice from start
print(b[:5])

# slice to end
print(b[2:])

# Use negative indexes to start the slice from the end of the string:
# From: "o" in "World!" (position -5)
# To, but not included: "d" in "World!" (position -2):
print(b[-5:-2])

print(b[:-5])
