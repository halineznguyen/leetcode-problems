class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        count = {}
        for i in arr:
            count[i] = count.get(i, 0) + 1

        if (len(count.values()) - len(set(count.values())) == 0):
            return True

        return False