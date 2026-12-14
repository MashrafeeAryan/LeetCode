class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        """
        We waant to to try a range of packages per day
        the min would be max(weights) because ouc ant devide a specif celemen package over days
        max should be sum of weights if you send everything in one day
        and a bianry sarch on t

        """
        left = max(weights)
        right = sum(weights)


        while left < right:
            days_taken = 1
            mid = (left+right)//2

            amount = 0
            for weight in weights:
                # mid is the amount of package we want to send each day
                if amount + weight <= mid:
                    amount+=weight
                else:
                    days_taken+=1
                    amount = weight
            
            if days_taken <= days:
                right = mid
            else:
                left = mid + 1
        
        return left
