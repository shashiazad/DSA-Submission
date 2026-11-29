class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        total = sum(w for w in weights)
        l, r, ans = max(weights), total, max(weights)
        while l <= r:
            mid = l + (r - l) // 2
            if self.canShip(weights, mid, days):
                ans = mid
                r = mid - 1
            else:
                l = mid + 1
        return ans
    def canShip(self, weights: List[int], maxCap: int, days: int) -> bool:
        cap = 0
        day = 1
        for w in weights:
            cap += w
            if cap > maxCap:
                cap = w
                day += 1
        return day <= days
            