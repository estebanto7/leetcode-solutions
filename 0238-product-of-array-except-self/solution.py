import numpy as np

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:

        answer = []
        prefix = np.cumprod(nums)
        postfix = np.cumprod(nums[::-1])[::-1]

        for i in range(len(nums)):
            if i == 0:
                m = 1 * postfix[i+1]
            elif i == len(nums) - 1:
                m = prefix[i-1] * 1
            else:
                m = prefix[i-1] * postfix[i+1]
            answer.append(int(m))

        return answer
            
