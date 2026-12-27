x=5
x+=3
print(x)

# Can be used inside print()?
# =   No
# +=  No
# :=  Yes
# +   Yes
# ==  Yes
# print(x+=3) will throw an error

x+=3    # x=x+3
x-=3    # x=x-3
x*=3    # x=x*3
x/=3    # x=x/3
x%=3    # x=x%3
x//=3   # x=x//3
x**=5   # x=x**3

# In Python, x &= 3 means bitwise AND assignment.
x = 5
x = x & 3
print(x)  # 1

# it convert both numbers into binary 
#       5 -> 0101
#       3 -> 0011
#           ------
# AND result 0001

"""

| Operator | Meaning | Equivalent |
|---|---|---|
| x &= 3 | Bitwise AND | x = x & 3 |
| x |= 3 | Bitwise OR | x = x \| 3 |
| x ^= 3 | Bitwise XOR | x = x ^ 3 |
| x <<= 3 | Left shift | x = x << 3 |
| x >>= 3 | Right shift | x = x >> 3 |

Remember: &= is different from and.
& performs a bitwise operation.
and performs a logical operation.

"""

# In Python, := is called the Walrus Operator (Assignment Expression).
# It allows you to assign a value to a variable and use that value in the same expression.

numbers = [1, 2, 3, 4, 5]

n = len(numbers)

if n > 3:
    print(n)

# using := Walrus Oparator
numbers = [1, 2, 3, 4, 5]

if (n := len(numbers)) > 3:
    print(n)

'''
Here is what happens:
1. len(numbers) calculates the length.
2. := assigns the result to n.
3. > 3 checks whether the value is greater than 3.
4. If true, print(n) executes.

'''

# Without wwalrus

data = input("Enter something: ")

while data != "exit":
    print(data)
    data = input("Enter something: ")

# With walrus

while (data := input("Enter something: ")) != "exit":
    print(data)

# = → Assign a value.         x = 10
# == → Compare two values.    x == 10
# := → Assign a value while using it in an expression.   if (x := 10) > 5:



