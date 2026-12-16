class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        n = len(numbers)
        left = 0
        right = n-1
        while left < right:
            current_some = numbers[left] + numbers[right]
            if current_some == target:
                return [left+1, right +1]
            elif current_some < target:
                left +=1
            else:
                right-=1
