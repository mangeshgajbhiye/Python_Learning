# Identity operators are used to compare the objects, not if they are equal, but if they are actually the same object, with the same memory location:
# is ---> Returns True if both variables are the same object
# is not ---> Returns True if both variables are not the same object

x=["apple","banana"]
y=["apple","banana"]
print(type(x),id(x))
print(type(y), id(y))

z=x
print(type(z),id(z),z)
print(x is z)   # True type and location both same
print(x is y)   # false type same but location different
print(y is z)   # False 
print(x == y)   # this True because only values are same 

# is not

print(x is not y)  # True,  if both variables do not point to the same object 