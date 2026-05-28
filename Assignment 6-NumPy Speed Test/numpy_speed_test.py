# NumPy Speed Test

import time
import numpy as np

# Creating 1 million numbers using Python list
python_list = list(range(1000000))

# Creating 1 million numbers using NumPy array
numpy_array = np.array(range(1000000))

# Measuring execution time for Python list
start_time = time.time()

python_result = [x * 2 for x in python_list]

end_time = time.time()

python_time = end_time - start_time

# Measuring execution time for NumPy array
start_time = time.time()

numpy_result = numpy_array * 2

end_time = time.time()

numpy_time = end_time - start_time

# Displaying results
print("===== EXECUTION TIME COMPARISON =====")

print(f"Python List Time : {python_time:.6f} seconds")
print(f"NumPy Array Time : {numpy_time:.6f} seconds")

# Observations
print("\n===== OBSERVATIONS =====")

print("1. NumPy arrays execute operations faster than Python lists.")
print("2. NumPy uses optimized vectorized operations for better performance.")
print("3. Python lists consume more processing time for large datasets.")