class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        triplet = []
        nums_sorted = sorted(nums)
        left = 0
        right = len(nums) -1
        for k in range (len(nums)-2):
            if nums_sorted[k]>0:
                break
            left = k + 1
            right = rigth = len(nums) -1
            while left < right:
                current_some = nums_sorted[left] + nums_sorted[right]
                if current_some == - nums_sorted[k]:
                    if [nums_sorted[k], nums_sorted[left], nums_sorted[right]] not in triplet:
                        triplet.append([nums_sorted[k], nums_sorted[left], nums_sorted[right]])
                    left +=1
                elif current_some > - nums_sorted[k]:
                    right -=1
                else:
                    left += 1
        return triplet





       