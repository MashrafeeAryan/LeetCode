class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """"
        Why not using a sliding wino with a seen set
        we will start left, right at 0
        1. keep a seen() set that sees which letters are in window
        2. when we encoutner a duplciate we try t reduce the window size till duplciate eos waway and try again

        """

        seen = set()

        left = 0
        maxLen = 0
        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left+=1
            
            seen.add(s[right])
            maxLen = max(maxLen, right-left+1)
        return maxLen
            