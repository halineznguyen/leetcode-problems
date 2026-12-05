# Complexity: O(n)? for n is the number of elements in s
class Solution:
    def isPalindrome(self, s: str) -> bool:
        # Converting
        s = ''.join(filter(str.isalnum, s.lower()))
        print(s)

        # Two pointers traverse
        left = 0
        right = len(s) - 1
        while left <= right:
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1
        
        return True