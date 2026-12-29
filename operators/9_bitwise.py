# Bitwise operators are used to compare (binary) numbers:

# & --> AND --> Sets each bit to 1 if both bits are 1
# | --> OR --> Sets each bit to 1 if one of two bits is 1
# ^ --> XOR --> Sets each bit to 1 if only one of two bits is 1
# ~ --> NOT --> Inverts all the bits

print(6 & 3)  # 2
# The binary representation of 6 is 0110
# The binary representation of 3 is 0011
#                                  ------
#                              2    0010

print(6 | 3) # 7
# The binary representation of 6 is 0110
# The binary representation of 3 is 0011
#                                  ------
#                              7 is 0111

# The ^ operator compares each bit and set it to 1 if only one is 1, otherwise (if both are 1 or both are 0) it is set to 0:
print(6 ^ 3)
# The binary representation of 6 is 0110
# The binary representation of 3 is 0011
#                                   -----
#                              5    0101

