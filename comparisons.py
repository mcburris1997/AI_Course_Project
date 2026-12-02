'''
This file will contain code for performing your comparisons. It should perform (or have a setting that lets us perform) ***ALL*** your comparisons when run. 
We recommend adding the ability to run a subset of the comparisons for testing purposes (as illustrated below). 
'''
import numpy as np

# Project in a nutshell: Weekly project resource scheduler

# Comparison 1 - backtracking search

# Backtracking search scenario: Project 1 requires 75 hours to complete. There are 4 project tasks.
# An app (30 hours), an automation (20 hours), a report (25 hours), and documentation (5 hours). 
# Project 2 has 2 project tasks, an app (25 hours), and a report (5 hours). Apps must be completed first,
# and documentation must be completed last. What is the optimal way to allocate available hours?
estimated_hours = 110

# Soduku implementation
initial_state = np.random.randint(0, 9, (9, 9))
for row in initial_state:
    print(" ".join(map(str, row)))





# Sources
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