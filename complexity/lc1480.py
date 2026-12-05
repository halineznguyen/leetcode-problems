# Complexity: O(n)
class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        answer = []
        current_sum = 0
        for num in nums:
            current_sum = current_sum + num
            answer.append(current_sum)

        return answer