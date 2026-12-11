class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        left = max(weights)
        right = sum(weights)
        def can_ship(cap: int) -> bool:
            needed_days = 1
            curr_load = 0
            for w in weights:
                if curr_load + w > cap:
                    needed_days += 1
                    curr_load = w
                else:
                    curr_load += w
            return needed_days <= days
        
        while left <= right:
            mid = left + (right - left) // 2
            if can_ship(mid) is True:
                right = mid - 1
            else:
                left = mid + 1
        return left
