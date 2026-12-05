'''
This file will contain the code needed to run a demonstration of your project. 

For the progress report, it should contain code that shows a brief demonstration of random agents attempting to solve each problem. 

For the final report, it should contain code that shows a brief demonstration of each algorithm attempting to solve each problem. 

In both cases, to make sure we can grade these all in time, please ensure that each demonstration is just long enough to show some
meaningful behavior. If your problem is chess playing, for example, you might show 5 moves from each player, where one player uses one 
algorithm and one player uses another. If your problem is snake, you might show game long enough for the player to eat two apples or die
(whichever comes first).
'''

# Brief demonstration of my project

# Backtracking demonstration showing how backtracking can be used to find all the combinations of ways
# to break up an 8 hour workday by hour long chunks.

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

    # Define the array and target values. For my scenario, I'm interested in how many
    # ways an 8 hour work day can be broken down into hour long chunks. That is why my
    # array contains numbers 1-8 and my target is 8. These values can be adjusted, for 
    # example, to get the same information by week, to only allow for 2 hour chunks of time
    # to be allocated instead of 1, ...
    arr = [1, 2, 3, 4, 5, 6, 7, 8]
    target = 8

    res = targetSumComb(arr, target)

    for v in res:
        print(" + ".join(map(str, v)))
    print(f" there are {len(res)} combinations")

# Notes
# I was completely unsure how to practically implement this in python. 


# Sources
# https://www.geeksforgeeks.org/dsa/combinational-sum/
# https://www.geeksforgeeks.org/python/python-user-defined-functions/
# https://www.geeksforgeeks.org/dsa/backtracking-algorithm-in-python/
# https://www.youtube.com/watch?v=utBw5FbYswk
# https://la60312.medium.com/leetcode-39-combination-sum-79df7114879a
# https://www.youtube.com/watch?v=GBKI9VSKdGg
# https://medium.com/@PythonicPioneer/combination-sum-and-its-variations-in-python-36c783aa9d22
# https://www.merriam-webster.com/dictionary/recur
# https://www.geeksforgeeks.org/python/python-list-pop-method/
# https://www.geeksforgeeks.org/python/__name__-a-special-variable-in-python/