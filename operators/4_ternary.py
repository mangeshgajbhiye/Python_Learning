# The ternary operator allows you to assign one value if a condition is true, and another if it is false:
num=6
x="Weekends!" if num > 5 else "Workday"

print(x)

# Note: The ternary operator is not an actual operator, it is a conditional expression

num = 6

x = "Fri" if num == 5 else "Sat" if num == 6 else "Sun" if num == 7 else "weekday"

print(x)