class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        """
        we are trying to find the max sum of the subarray
        let's assume the current sum is nums[0]

        """
        curr_sum = nums[0]
        max_sum = nums[0]

        for i in range(1, len(nums)):

            if curr_sum < 0:
                curr_sum = 0

            curr_sum+=nums[i]

            max_sum = max(max_sum, curr_sum)


        
        return max_sum