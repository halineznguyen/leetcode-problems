class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        anagrams = {}
        for ana in strs:
            sorted_ana = ''.join(sorted(ana))
            if sorted_ana in anagrams:
                anagrams[sorted_ana].append(ana)
                continue
            anagrams[sorted_ana] = [ana]
        print(anagrams.values())
        
        return [a for a in anagrams.values()]

# Complexity