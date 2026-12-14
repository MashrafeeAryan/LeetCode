class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        """
        We can do a binary search on the range of speed [1,max(piles)] and try to find which speed will let her finsih less than h hours also find th emnimum
        """
        left = 1
        right = max(piles)

        while left < right:
            mid = (left+right)//2

            # pile/hour = pile/speed = hour
            hours = 0
            for pile in piles:
                hours += math.ceil(pile/mid)
            
            if hours <= h:
                right = mid # we cna try to go lower also mid is still a vlaid answer so we do not remvoe it
            else:
                left = mid + 1
        
        return left