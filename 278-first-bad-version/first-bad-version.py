# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        """
        U:
        n versions [1 - n] inclusive
        Versions: are sequential 
        1. we can loop through it 1-n O(n)
        1. normal bianry earch define left, right
        2. mid = (left+right)//2
        3. if  not isBadversion(mid):
            left = mid + 1
            elif isBadVersion(mid):
                right = mid 
            


        

        """

        left = 1
        right = n

        while left < right:
            mid = (left+right)//2

            if not isBadVersion(mid):
                left = mid + 1
            elif isBadVersion(mid):
                right = mid
        
        return left