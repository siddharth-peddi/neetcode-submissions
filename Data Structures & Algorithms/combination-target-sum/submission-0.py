class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = [] # stores the solution
        combination = [] # stores the current combination

        def dfs(i, total): # accepts index and total
            if total > target or i == len(nums): # base case 1
                return

            if total == target: # base case 2
                result.append(combination.copy()) # adds that to the res
                return 
            
            combination.append(nums[i]) # add that no. to the combination
            dfs(i, total + nums[i]) # increase the total at the same index

            combination.pop() # pop the last combination to explore other possibilities
            dfs(i + 1, total) # explore the next index

        dfs(0, 0) # initializing dfs
        return result 