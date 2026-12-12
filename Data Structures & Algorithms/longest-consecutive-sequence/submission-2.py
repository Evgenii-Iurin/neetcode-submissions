class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        lookup = set(nums)
        res = 0

        for num in lookup:
            if num - 1 in lookup:
                continue

            cur_res = 1
            next = num + 1

            while True:
                if next in lookup:
                    cur_res += 1
                    next += 1 
                else:
                    break
            
            res = max(res, cur_res)

        return res