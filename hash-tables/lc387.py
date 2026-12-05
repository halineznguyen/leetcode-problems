class Solution:
    def firstUniqChar(self, s: str) -> int:
        count = {}
        for ch in s:
            count[ch] = count.get(ch, 0) + 1

        for ch in s:
            if count[ch] == 1:
                return s.index(ch)
        
        return -1