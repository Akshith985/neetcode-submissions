class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        list1=[]
        n = len(nums)
        if k <= 0:
            return nums
        else:
            k = k%n
            rev = nums[::-1]
            sub1 = rev[:k][::-1]   
            sub2 = rev[k:][::-1]   
            nums[:] = sub1 + sub2