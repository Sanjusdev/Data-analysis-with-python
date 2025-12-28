 #Extract the last 3 elements from the array
import numpy as np
array = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90])
sliced_array = array[-3:]
print(sliced_array)


import numpy as np
arr = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90, 100])

# Slice and print every third element starting from index 1
print("Every 3rd element from index 1:", arr[1::3])

# Print the last 4 elements using negative indexing
print("Last 4 elements:", arr[-4:])

# Replace the values at even indices with -1
arr[::2] = -1
print("After replacing even indices with -1:", arr)

# Fancy indexing to extract positions [2, 4, 6, 8]
positions = arr[[2, 4, 6, 8]]
print("Fancy indexed values:", positions)

 
