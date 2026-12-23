class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:

        map = {}

        for i in range(len(nums)):
            if nums[i] in map.keys():
                map[nums[i]] += 1
            else:
                map[nums[i]] = 1

        top_k_keys = sorted(map, key=map.get, reverse=True)[:k]
        return top_k_keys

        
        

        