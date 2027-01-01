class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = [] # stores the final result
        subset = [] # stores the temp. subsets

        def dfs(i):
            if i == len(nums): #if the dfs covered all the numbers
                result.append(subset.copy()) #save a copy
                return
            
            subset.append(nums[i]) # add it to the subset
            dfs(i + 1) # and move to the next index

            subset.pop() # pop it and explore without that element
            dfs(i + 1) # move further
        
        dfs(0) # call the function at the 0 index 
        return result # return the result