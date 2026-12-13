class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        """
        U: 
        We are trying to divide all the array by a divisor and sum the result. 
        Note when divideing do mat.ceil()
        the result should be ess than or equal to threshold we are trying to find the minimum threshold
        so let's use a binary search to check what divisors should give us less than or equal to theshold
        what is the least possible divisor we need min(nums) the hgiest divisor shold be sum (nums)
        """

        left = 1
        right = max(nums)

        while left < right:
            min_divisor = (left+right)//2

            result =0
            for num in nums:
                result+=(math.ceil(num/min_divisor))

            if result <= threshold:
                right = min_divisor
            else:
                left = min_divisor+1
            
        
        return left