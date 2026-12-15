class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:

        sorted_nums = sorted(nums)

        for i in range(len(nums)-1):
            j = i+1
            if sorted_nums[i] == sorted_nums[j]:
                return True
        return False

