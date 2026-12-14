class Solution:
    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        """
        k is how many flowers in eeach boquet
        m is how many boquet
        each of the bloomday elemnt is just one flower
        """
        if len(bloomDay) < (m*k):
            return -1

        # what is the rang of days we need to search
        # min(bloomday) tp max(bloomday)
        # what do we acutlaly wnat to do
        # we want to see: let's say we choose min of 5 days
        # we can loop through bloom day and count how many flowers we can find withing 5 days
        # if it is enough we are good or else we cna update our pointers

        left = min(bloomDay)
        right = max(bloomDay)
        while left < right:
            mid = (left+right)//2
            consecutive = 0
            bouquets = 0
            for day in bloomDay:
                if day<= mid:
                    consecutive+=1
                else: 
                    consecutive = 0
                if consecutive == k:
                    bouquets +=1
                    consecutive = 0
            
            if bouquets >=m:
                right = mid
            else:
                left = mid +1
        return left
                
