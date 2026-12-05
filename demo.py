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

# Function that takes 2 inputs - workers and project_hours
def main_fun(possible_hours = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
                 11, 12, 13, 14, 15, 16, 17, 18, 19, 20,
                 21, 22, 23, 24, 25, 26, 27, 28, 29, 30,
                 31, 32, 33, 34, 35, 36, 37, 38, 39, 40], project_hours = 40):
    output = []
    length = len(possible_hours)

    def backtracking_fun(combination, start):
        if sum(combination) == possible_hours:
            output.append(combination[:])
            return

        if sum(combination) > possible_hours:
            return

        for index in range(start, length):
            combination.append(possible_hours[index])
            backtracking_fun(combination, [index])
            combination.pop()
    backtracking_fun([], 0)
    return output


    


# Sources
# https://www.geeksforgeeks.org/python/python-user-defined-functions/
# https://www.geeksforgeeks.org/dsa/combinational-sum/
# https://www.geeksforgeeks.org/dsa/backtracking-algorithm-in-python/
# https://www.youtube.com/watch?v=utBw5FbYswk
# https://la60312.medium.com/leetcode-39-combination-sum-79df7114879a