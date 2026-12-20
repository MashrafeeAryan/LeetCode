class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        """
        We are trying to find the number of subraays whose sum equals to k
        Do we have negative k?
        or do we have negative values in nums?
        and nums has to exist
        and k can be 0
        subarrays will store the numbers of subarrays that equals to k

        seen frequncy map that stores running sum as key and frequncy of that running sum as value
        so we loop throuhg nums
        """
        subarrays = 0
        seen = defaultdict(int)
        seen[0] = 1
        curr_sum = 0
        for idx, num in enumerate(nums):
            curr_sum+=num
            if curr_sum - k in seen:
                subarrays+= seen[curr_sum - k]
            seen[curr_sum]+=1
        
        return subarrays