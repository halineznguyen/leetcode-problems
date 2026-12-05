class Solution:
    def search(self, nums: list[int], target: int) -> int:
        # Keep two pointers to track the start and end of the section we wanna check if target is in it
        lo = 0
        hi = len(nums) - 1
        while lo <= hi:
            mid = (lo + hi) // 2

            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                lo = mid + 1
            else:
                hi = mid - 1
        
        return -1