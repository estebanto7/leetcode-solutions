class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:

        numset = set(nums)
        streak = 0 

        for n in numset:
            if (n-1) not in numset:
                lenght = 1
                while (n+lenght) in numset:
                    lenght += 1 
                streak = max(lenght, streak)
        
        return streak
