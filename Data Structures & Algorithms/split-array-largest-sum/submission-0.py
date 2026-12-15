class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        left = max(nums)
        right = sum(nums)

        def can_split(max_allowed: int) -> bool:
            pieces = 1
            curr_sum = 0

            for num in nums:
                if curr_sum + num > max_allowed:
                    pieces += 1
                    curr_sum = num
                else:
                    curr_sum += num

            return pieces <= k

        while left <= right:
            mid = left + (right - left) // 2
            if can_split(mid):
                right = mid - 1
            else:
                left = mid + 1

        return left