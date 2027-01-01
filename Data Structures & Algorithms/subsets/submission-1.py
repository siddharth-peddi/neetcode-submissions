class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = [] # stores the final result
        subset = [] # stores the temp. subsets

        def dfs(i):
            if i == len(nums):
                result.append(subset.copy())
                return
            
            subset.append(nums[i])
            dfs(i + 1)

            subset.pop()
            dfs(i + 1)
        
        dfs(0)
        return result