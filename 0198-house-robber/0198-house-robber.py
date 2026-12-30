class Solution:
    def rob(self, nums: list[int]) -> int:
        """
          CANT ROB ADJACENT HOUSES
          [0,1,2,3,4,5]
          [1,2,3,1,7,8]
          ALL EVEN INDEX SUM
          ALL ODD INDEX SUM

        """
        if len(nums) == 1:
            return nums[0]
        dp = [0]*len(nums)
        dp[0] = nums[0]
        dp[1] = max(nums[0], nums[1])
        for i in range(2, len(nums)):
            # at every house we have two choices
            # skip this house nums[i] + dp[i-1]
            # rob the house nums[i] = dp[i-2]
            dp[i] = max(dp[i-1], nums[i]+dp[i-2]) 
        return dp[-1]