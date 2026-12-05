'''
This file will contain code for performing your comparisons. It should perform (or have a setting that lets us perform) ***ALL*** your comparisons when run. 
We recommend adding the ability to run a subset of the comparisons for testing purposes (as illustrated below). 
'''

# Comparison 1 - Original implementation from demo. Backtracking used to find all combinations of ways
# to break up an 8 hour workday into hour long chunks.

# Define function that generates all array combinations that sum to the defined target
def makeCombination(arr, remSum, cur, res, index):
    if remSum == 0:
        res.append(list(cur))
        return

    # Handle scenario when the remaining sum is less than 0
    # or if the index is greater than or equal to the array length
    if remSum < 0 or index >= len(arr):
        return

    # Append the current element to the combination
    cur.append(arr[index])

    # Continue with making combinations with the same index
    makeCombination(arr, remSum - arr[index], cur, res, index)

    # Removes the latest element from the combination
    cur.pop()
    makeCombination(arr, remSum, cur, res, index + 1)

# Function designed to find every combination of elements 
# in the arrary that sum to the defined target
def targetSumComb(arr, target):

    # Store combinations
    cur = []

    # Store valid combinations
    res = []
    makeCombination(arr, target, cur, res, 0)

    return res

# __name__ is a special variable. See referenced source for more information.
if __name__ == "__main__":

    # Define the array and target values.
    arr = [1, 2, 3, 4, 5, 6, 7, 8]
    target = 8

    res = targetSumComb(arr, target)

    for v in res:
        print(" + ".join(map(str, v)))
    print(f" there are {len(res)} combinations") 

# Comparison 2 - Implementation where I'm interested in seeing all the ways I can allocate partial days (2 hours), half days (4 hours)
# and full days (8 hours) to specific work tasks over a 40 hour period which represents the standard work week.

# Define function that generates all array combinations that sum to the defined target
def makeCombination(arr, remSum, cur, res, index):
    if remSum == 0:
        res.append(list(cur))
        return

    # Handle scenario when the remaining sum is less than 0
    # or if the index is greater than or equal to the array length
    if remSum < 0 or index >= len(arr):
        return

    # Append the current element to the combination
    cur.append(arr[index])

    # Continue with making combinations with the same index
    makeCombination(arr, remSum - arr[index], cur, res, index)

    # Removes the latest element from the combination
    cur.pop()
    makeCombination(arr, remSum, cur, res, index + 1)

# Function designed to find every combination of elements 
# in the arrary that sum to the defined target
def targetSumComb(arr, target):

    # Store combinations
    cur = []

    # Store valid combinations
    res = []
    makeCombination(arr, target, cur, res, 0)

    return res

# __name__ is a special variable. See referenced source for more information.
if __name__ == "__main__":

    # Define the array and target values.
    arr = [2, 4, 8]
    target = 40

    res = targetSumComb(arr, target)

    for v in res:
        print(" + ".join(map(str, v)))
    print(f" there are {len(res)} combinations")

# Sources
# https://www.geeksforgeeks.org/dsa/combinational-sum/
# https://www.geeksforgeeks.org/dsa/backtracking-algorithm-in-python/
# https://www.geeksforgeeks.org/dsa/m-coloring-problem/
# https://www.geeksforgeeks.org/dsa/backtracking-algorithms/
# https://www.geeksforgeeks.org/dsa/backtracking-to-find-all-subsets/
# https://www.geeksforgeeks.org/dsa/introduction-to-backtracking-2/
# https://www.geeksforgeeks.org/dsa/sudoku-backtracking-7/
# https://www.geeksforgeeks.org/dsa/combinational-sum/
# https://www.geeksforgeeks.org/artificial-intelligence/local-search-algorithm-in-artificial-intelligence/
# https://www.youtube.com/watch?v=L0NxT2i-LOY
# https://www.geeksforgeeks.org/dsa/sudoku-backtracking-7/
# https://www.statology.org/numpy-random-matrix/
# https://www.geeksforgeeks.org/python/python-string-join-method/
# https://www.w3schools.com/python/ref_func_map.asp
# https://www.w3schools.com/python/ref_func_str.asp
# https://www.w3schools.com/python/ref_func_range.asp
# https://www.w3schools.com/python/trypython.asp?filename=demo_ref_range
# https://www.itdojo.com/blog/using-percent-sign-in-python/
# https://www.google.com/search?q=modulus+meaning
# https://www.youtube.com/watch?v=tvP_FZ-D9Ng
# https://www.youtube.com/watch?v=eAFcj_2quWI