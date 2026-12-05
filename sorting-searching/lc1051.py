# Complexity: O(n^2) for n is the number of elements in heights (and expected)
class Solution:
    def heightChecker(self, heights: list[int]) -> int:
        # Sort the heights list first using selection sort
        expected = heights[:]
        n = len(expected)
        for i in range(n - 1):
            min_height_idx = i
            for j in range(i + 1, n):
                if expected[j] < expected[min_height_idx]:
                    min_height_idx = j

            # Move the min to correct position
            expected[i], expected[min_height_idx] = expected[min_height_idx], expected[i]

        count = 0
        print(heights)
        print(expected)
        for i in range(n):
            if heights[i] != expected[i]:
                count += 1

        return count
        