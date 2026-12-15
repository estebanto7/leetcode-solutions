class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        map = {}

        for i in range(len(nums)):
            dif = target - nums[i]
            if dif not in map.keys():
                map[nums[i]] = i
            else:
                y = [i, map[dif]]
        return y
            

        