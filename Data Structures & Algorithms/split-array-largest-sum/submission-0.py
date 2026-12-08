class Solution:
    def possible(self, nums: List[int], m: int) -> int:
        tempS, count = 0, 0
        for n in nums:
            if tempS + n <= m:
                tempS = tempS + n
            else:
                count += 1
                tempS = n
        return count + 1


    def splitArray(self, nums: List[int], k: int) -> int:
        l, r = max(nums), sum(nums)
        ans = 0
        while l <= r:
            m = l + (r -l) // 2
            count = self.possible(nums, m)
            if count <= k:
                ans = m
                r = m - 1
            else:
                l = m + 1
        return ans
