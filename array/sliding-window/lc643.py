class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        window = sum(nums[:k]) / k
        best = window
        for right in range(k, len(nums)):
            window = (window + nums[right] - nums[right - k]) / k
            best = max(best, window)
        return best
        