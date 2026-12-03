class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        tracker = {}
        for i in range(len(nums)):
            if nums[i] in tracker:
                # Found duplicate
                j = tracker[nums[i]] # 0
                
                if abs(i - j) <= k:
                    return True

            tracker[nums[i]] = i

        return False

    """
    {
        1: 0,
        2: 1,
        3: 2

    }

    """