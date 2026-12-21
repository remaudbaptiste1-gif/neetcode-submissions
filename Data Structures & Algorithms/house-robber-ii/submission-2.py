from functools import cache

class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        else:
            numsI = nums[1:]
            numsNI = nums[:len(nums)-1]

            def rob_linear(nums: List[int]) -> int:
                n = len(nums) -1 

                @cache 
                def dfs(k):
                    if k == 0:
                        return nums[0]
                    if k ==1:
                        return max(nums[0], nums[1])
                    return max(nums[k]+dfs(k-2), dfs(k-1))
                return dfs(n)

            return max(rob_linear(numsI), rob_linear(numsNI))
    
        