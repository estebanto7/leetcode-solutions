class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:

        stack = set()

        for n in nums:
            if n in stack:
                return True
            else: 
                stack.add(n)
        return False
