class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        window: set[int] = set()

        for i, num in enumerate(nums):
            if i > k:
                window.remove(nums[i - k - 1])

            if num in window:
                return True

            window.add(num)

        return False