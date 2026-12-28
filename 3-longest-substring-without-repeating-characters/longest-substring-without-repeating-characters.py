class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """
        U:
        -input s
        -outpuit in the largest size of a sustring
        
        M:
        P:
        1. intizzlie left and right
        2. loop throuhg s
        3. add every char to seen
        4. if dupliate: or while duplicat
        5. max(curr_size, largest_size)
        5. move left 
        6. remove left from seen   

        I:
        R:
        E:
    """

        left = 0
        largest_size = 0
        seen = set()
        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left+=1
            
            seen.add(s[right])
            largest_size = max(largest_size, right-left+1)

        
        return largest_size
            
