class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        duplicate = len(set(nums)) < len(nums)
        return duplicate