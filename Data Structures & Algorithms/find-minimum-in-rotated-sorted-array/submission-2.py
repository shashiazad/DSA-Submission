class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        mini = float('inf')
        while l <= r:
            m = l + (r - l) //2
            if nums[l] <= nums[m]:
                mini = min(mini, nums[l])
                l = m + 1
            elif nums[m] <= nums[r]:
                mini = min(mini, nums[m])
                r = m - 1
            else:
                return nums[0]
        return mini
