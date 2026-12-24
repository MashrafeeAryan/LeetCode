class Solution:
    def longestPalindrome(self, s: str) -> str:
        max_size = 0
        longest_left, longest_right = 0,0
        def find_max_palindrome(left, right):
            nonlocal max_size, longest_left, longest_right            
            while left >=0 and right < len(s) and s[left] == s[right]:
                if right-left+1 > max_size:
                    longest_left = left
                    longest_right = right
                    max_size = right-left+1
                left-=1
                right+=1
            
        for i in range(len(s)):
            left, right = i, i
            find_max_palindrome(left, right)
            if len(s)>1:
                left, right = i, i+1
                find_max_palindrome(left, right)


     
        return s[longest_left: longest_right+1]
