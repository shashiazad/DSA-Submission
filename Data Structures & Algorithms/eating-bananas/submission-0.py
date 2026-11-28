class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r, ans = 1, max(piles), max(piles)
        while l <= r:
            mid = l + (r - l) // 2
            if self.canFinish(piles, mid, h):
                ans = mid
                r = mid - 1
            else:
                l = mid + 1
        return ans
    def canFinish(self, piles: List[int], perHr: int, h: int) -> bool:
        hours = 0
        for p in piles:
            hours += math.ceil(p / perHr)
        return hours <= h
        