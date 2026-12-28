class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        """
        U: 
        input: array of int and target = k
        output: number of widows
        P:
        - simple brute force would be just to create left,right pointer and

        1. seen dict
        2. will store running_sum - k as key and the no times as value
        3. loop thorugh nums add it curr_sum
        4. if running_sum - k:
        add their freq to out subarrays
        I:
        R:
        E:

        """ 
        seen = defaultdict(int)
        seen[0] = 1
        curr_sum = 0
        subarrays = 0
        for idx, num in enumerate(nums):
            curr_sum+=num
            if curr_sum - k in seen:
                subarrays += seen[curr_sum-k]
            seen[curr_sum]+=1

        return subarrays