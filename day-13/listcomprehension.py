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


#sliding window technique
a=[1,2,4,2,4,5,7,8,9,10,2,3,2,2,2,4,5]
i=0
j=0
maxx=0
count=0
while(j+1<len(a) and i<=j):
    if(a[j]<a[j+1]):
        count+=1
        j+=1
    else:
        if(count>maxx):
            maxx=count
        count=1
        i=j+1
        j=i
print(maxx)
        
    
    
a=[1,2,4,2,4,6,2,5,4]
i=0
maxx=0
while(i<len(a)):
    j=i
    le=1
    while(j+1<len(a)):
        if(a[j]<a[j+1]):
            le+=1
        else:
            if(le>maxx):
                maxx=le
            break
        j+=1
    i+=1
print(maxx)

#sliding window technique
a=[1,2,4,2,4,5,7,8,9,10,2,3,2,2,2,4,5]
i=0
j=0
maxx=0
count=0
while(j+1<len(a) and i<=j):
    if(a[j]<a[j+1]):
        count+=1
        j+=1
    else:
        if(count>maxx):
            maxx=count
        count=1
        i=j+1
        j=i
print(maxx)