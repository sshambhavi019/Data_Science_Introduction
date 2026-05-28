import numpy as np

# =========================================
# Creating NumPy Array
# =========================================

numbers = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

print("\nOriginal Array :")
print(numbers)


# =========================================
# Array Operations
# =========================================

print("\nValues Greater Than 5 :")
print(numbers[numbers > 5])

print("\nAdd 5 To Every Element :")
print(numbers + 5)

print("\nMultiply Array By 2 :")
print(numbers * 2)

print("\nSquare Of Elements :")
print(numbers ** 2)

print("\nElements From Index 1 To 4 :")
print(numbers[1:5])

print("\nReverse Array :")
print(numbers[::-1])

print("\nLast 5 Elements In Reverse :")
print(numbers[:4:-1])


# =========================================
# 2D Array Creation
# =========================================

matrix = [
    [1, 2, 3],
    [3, 4, 5],
    [5, 6, 7]
]

matrix_array = np.array(matrix)

print("\n2D NumPy Array :")
print(matrix_array)


# =========================================
# Accessing Elements
# =========================================

print("\nSecond Row :")
print(matrix_array[1])

print("\nThird Row :")
print(matrix_array[2])

print("\nLast Row :")
print(matrix_array[-1])

print("\nMiddle Element :")
print(matrix_array[1][1])

print("\nLast Element Of Second Row :")
print(matrix_array[1][-1])

print("\nSecond Last Element Of Last Row :")
print(matrix_array[-1][-2])

print("\nFirst Element Of Second Row :")
print(matrix_array[1][0])


# =========================================
# Updating Array Values
# =========================================

matrix_array[0][0] = 12

print("\nUpdated Matrix :")
print(matrix_array)


# =========================================
# Matrix Addition
# =========================================

sum_matrix = matrix_array + matrix_array

print("\nMatrix After Addition :")
print(sum_matrix)


# =========================================
# Nested Array Display
# =========================================

print("\nNested Matrix Structure :")
print([[matrix_array], [matrix_array]])          