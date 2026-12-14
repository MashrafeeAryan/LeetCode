class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        """
        U: We are given an array and we are trying to find subarrays whose sum is k
        k can be negative
        If we do a sliding window with left and right pointer, what will be our condition to say we move the left pointer - 
        - can't say curr_sum < 0 because sum can be negative
        If we do k-curr_element, we need to knoow what wether the result is in nums but an ubarray can be of any size so we need to know whether sum of adjacent vals s result

        """
        seen = {}

        running_sum = 0
        subarray = 0
        for i in range(len(nums)):
            running_sum += nums[i]
            val = running_sum - k
            if running_sum == k:
                subarray+=1
            if val in seen:
                subarray+= seen[val]
            seen[running_sum] = seen.get(running_sum, 0)+1  

        return subarray