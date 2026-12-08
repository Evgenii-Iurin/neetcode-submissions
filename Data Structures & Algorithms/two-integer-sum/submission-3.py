from collections import defaultdict

"""
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        lookup = defaultdict(list)
        for i in range(len(nums)):
            lookup[nums[i]].append(i)
        
        for i in range(len(nums)):
            t = target - nums[i]
            candidates = lookup[t]
            for j in candidates:
                if i == j:
                    continue
                return [j, i] if j < i else [i, j]
"""


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        lookup = dict()
        
        for i in range(len(nums)):
            t = target - nums[i]
            if t in lookup:
                j = lookup[t]
                return [j, i] if j < i else [i, j]

            if nums[i] not in lookup:
                lookup[nums[i]] = i


