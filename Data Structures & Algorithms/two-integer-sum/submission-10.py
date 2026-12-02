class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        counter = {}
        
        for i in range(len(nums)):
            difference = target - nums[i]

            # Check if we have passed the number we need
            if difference in counter:
                # return idx of number already passed, and nums[i]
                return [counter[difference], i]

            counter[nums[i]] = i

        # {3: 0, 2: 1}
        # i = 2
            