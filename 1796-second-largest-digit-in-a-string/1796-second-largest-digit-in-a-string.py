class Solution:
    def secondHighest(self, s: str) -> int:
        """
    	P:
        

        """
        digits = []
        for ch in set(s):
            if ch.isdigit():
                digits.append(int(ch))
        
        if len(digits) < 2:
            return -1
        
        digits.sort()
        return digits[-2]
        
