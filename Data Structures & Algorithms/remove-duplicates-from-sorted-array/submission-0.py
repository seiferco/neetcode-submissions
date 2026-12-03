class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        tracker = set()
        i = 0
        while i < len(nums):
            if nums[i] in tracker:
                nums.pop(i)
            else:
                tracker.add(nums[i])
                i += 1

        return len(nums)

