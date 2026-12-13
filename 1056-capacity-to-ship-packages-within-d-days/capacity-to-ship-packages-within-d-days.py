class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        """
            We want to try minimum capacity
``          U: We are given a series of weights. We want to send all of the packages withing days given. we are trying to find the minimum  weight we can send each day while making sure we send everything within days
            for first example
            we are trying to send weights within 5 days. so what we can try to do is.
            find the total weight we need to send. / days to see how much we ened to send each day math.ceil(the answer). 
            so for this we get 55/5 = 11
            So we need atleast 11 kgs each day to finish it withing five days
            but let's check first if it is valid
            we need to keep adding weights while looping thorugh it till we rech 11
            days_taken = 0
            so for i in range(len(weights)):
                running_sum += weights[i]
                if running_sum >=11:
                    days_taken+=1
            lets try thhis with frist example
            1+2+3+4 = 10 . we sjould stop here because we cannot exceed the amixum weight
            so the actual if els should be
                if running_sum + weights[i] <=11:
                    days_taken+=1
                    running_sum+=weights[i]
                else:
                    running_sum = 0
                    running_sum+=wights[i]

                if we do this it takes 6 dys not 5.
                so we keep increasing the number 11 till we reach a number that makes sure days_taken is less than or equal to 5


        """ 

        minimum_weight = max(max(weights), math.ceil(sum(weights)/days))
        left = max(weights)
        right = sum(weights)
        while left < right:
            minimum_weight = (left+right)//2
            running_sum = 0
            days_taken = 1
            for i in range(len(weights)):
                if running_sum + weights[i] > minimum_weight:
                    days_taken+=1
                    running_sum =weights[i]
                else:
                    running_sum+=weights[i]
            
            if days_taken <= days:
                right = minimum_weight
            else:
                left = minimum_weight +1
            
        return left