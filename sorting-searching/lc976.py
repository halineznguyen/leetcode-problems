# Complexity: O(n) for n is the num of elements in nums

class Solution:
    def largestPerimeter(self, nums: list[int]) -> int:
        largest = 0
        # Sort the array first to check for sum of adjacent nums against next num
        nums.sort()
        for i in range(1, len(nums) - 1):
            total_sides = nums[i] + nums[i - 1]
            if total_sides > nums[i + 1]:
                largest = total_sides + nums[i + 1]

        return max(largest, 0)