# simply put an f in front of the string literal, and add curly brackets {} as placeholders for variables and other operations.
age=35
txt=f"My name is mangesh, I am {age}"
print(txt)

# A placeholder can contain variables, operations, functions, and modifiers to format the value.
# A modifier is included by adding a colon : followed by a legal formatting type, like .2f which means fixed point number with 2 decimals:

price=59
txt=f"The price is {price:.2f} dollars"
print(txt)

print("This will\r insert backslash")
