import math

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        
        answer = []

        for i in range(len(nums)):
            copy = nums.copy()
            copy.pop(i)
            answer.append(math.prod(copy))

        return answer