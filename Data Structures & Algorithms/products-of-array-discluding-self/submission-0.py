class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        t = 1
        zero_count = 0 
        output = [0] * len(nums) 

        for i in range(len(nums)):
            if zero_count == 2:
                break
            if nums[i] == 0:
                zero_count += 1
                continue

            t *= nums[i]

        for i in range(len(nums)):
            if zero_count == 2:
                output = [0] * len(nums)
                break

            if nums[i] == 0:
                output = [0] * len(nums)
                output[i] = t
                break

            output[i] = t // nums[i]

        return output
