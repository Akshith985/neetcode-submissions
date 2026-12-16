
class Solution:
    def findInMountainArray(self, target: int, mountain_arr: "MountainArray") -> int:
        n = mountain_arr.length()
        cache: dict[int, int] = {}

        def get_val(idx: int) -> int:
            if idx not in cache:
                cache[idx] = mountain_arr.get(idx)
            return cache[idx]

        left, right = 0, n - 1
        while left < right:
            mid = left + (right - left) // 2
            if get_val(mid) < get_val(mid + 1):
                left = mid + 1
            else:
                right = mid
        peak = left

        left, right = 0, peak
        while left <= right:
            mid = left + (right - left) // 2
            val = get_val(mid)
            if val == target:
                return mid
            elif val < target:
                left = mid + 1
            else:
                right = mid - 1

       
        left, right = peak + 1, n - 1
        while left <= right:
            mid = left + (right - left) // 2
            val = get_val(mid)
            if val == target:
                return mid
            elif val < target:
                right = mid - 1
            else:
                left = mid + 1

        return -1