# Clock shows h hours, m minutes and s seconds after midnight.

# Your task is to write a function which returns the time since midnight in milliseconds.

# Example:
# h = 0
# m = 1
# s = 1

# result = 61000
# Input constraints:

# 0 <= h <= 23
# 0 <= m <= 59
# 0 <= s <= 59


def past(h, m, s):
    return(h*3600000) + (m*60000) + (s*1000)
print(past(0, 1, 1))

# Let's learn about list comprehensions! You are given three integers  and  representing the dimensions of a cuboid along with an integer . Print a list of all possible coordinates given by  on a 3D grid where the sum of  is not equal to . Here, . Please use list comprehensions rather than multiple loops, as a learning exercise.

# Example




# All permutations of  are:
# .

# Print an array of the elements that do not sum to .


# Input Format of it

# Four integers  and , each on a separate line.  fv

# Constraints ARE WHAT WE DO TO BE LEARNED

# Print the list in lexicographic increasing order.

# Sample Input 0

# 1
# 1
# 1
# 2
# Sample Output 0

# [[0, 0, 0], [0, 0, 1], [0, 1, 0], [1, 0, 0], [1, 1, 1]]
# Explanation 0

# Each variable  and  will have values of  or . All permutations of lists in the form .
# Remove all arrays that sum to  to leave only the valid permutations.

# Sample Input 1

# 2
# 2
# 2
# 2
# Sample Output 1

# [[0, 0, 0], [0, 0, 1], [0, 1, 0], [0, 1, 2], [0, 2, 1], [0, 2, 2], [1, 0, 0], [1, 0, 2], [1, 1, 1], [1, 1, 2], [1, 2, 0], [1, 2, 1], [1, 2, 2], [2, 0, 1], [2, 0, 2], [2, 1, 0], [2, 1, 1], [2, 1, 2], [2, 2, 0], [2, 2, 1], [2, 2, 2]]


# if __name__ == '__main__':
#     x = int(input())
#     y = int(input())
#     z = int(input())
#     n = int(input())
#     result = [
#     [i, j, k] 
#     for i in range(x + 1) 
#     for j in range(y + 1) 
#     for k in range(z + 1) 
#     if (i + j + k) != n
# ]

# print(result)


#20.LCM and HCF (GCD)
def gcd(x, y):
    while(y):
        x, y = y, x % y
    return x
def lcm(x, y):
    lcm = (x * y) // gcd(x, y)
    return lcm

print(f'gcd: {gcd(12,15)}')
print(f'lcm: {lcm(12,15)}')




if __name__ == '__main__':
    x = int(input())
    y = int(input())
    z = int(input())
    n = int(input())
    result = [
    [i, j, k] 
    for i in range(x + 1) 
    for j in range(y + 1) 
    for k in range(z + 1) 
    if (i + j + k) != n
]

print(result)