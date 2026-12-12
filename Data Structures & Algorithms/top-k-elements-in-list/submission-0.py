class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for _ in range(len(nums) + 1)]
        res = []


        f = dict()
        for num in nums:
            if num in f:
                f[num] += 1
            else:
                f[num] = 1

        for number, frequency in f.items():
            buckets[frequency].append(number)
       

        for bucket in buckets[::-1]:
            if len(res) > k:
                break
            res += bucket

        return res[:k]