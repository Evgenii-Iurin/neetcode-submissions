class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for j in range(len(nums) - 1):
            for i in range(j+1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [j,i]

