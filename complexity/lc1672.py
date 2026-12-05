# Complexity: O(n x m) for n is the number of elements in accounts
# m is the number of elements in each customer's account
class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        current_richest = 0
        for customer in accounts:
            wealth = 0
            for money in customer:
                wealth = wealth + money
                if current_richest < wealth:
                    current_richest = wealth
        
        return current_richest