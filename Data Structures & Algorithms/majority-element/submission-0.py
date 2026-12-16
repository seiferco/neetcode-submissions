class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        counter = defaultdict(int)
        maxCount = 0
        res = 0
        for i, num in enumerate(nums):
            counter[num] += 1
            if counter[num] > maxCount:
                maxCount = counter[num]
                res = num

        return res

              