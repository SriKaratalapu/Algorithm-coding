# Write a recursive function all_subsets(lst) that
#  returns every subset of a list (power set) — 
# for each element, branch into "include it" 
# / "exclude it," similar structure to 
# the binary template branching.
import time

def subsets(nums):

    n = len(nums)
    res,sol  = [],[]

    def backtrack(i):

        if n == i:
            res.append(sol[:])
            time.sleep(2)
            return

        # Exclude current number
        backtrack(i+1)

        # Include current number
        sol.append(nums[i])
        backtrack(i+1)
        sol.pop()

    backtrack(0)
    return res

nums = [1,2,3]

print(subsets(nums))