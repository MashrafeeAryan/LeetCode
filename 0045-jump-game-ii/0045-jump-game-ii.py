class Solution:
    def jump(self, nums: list[int]) -> int:
        """
        Jumps:
            wE HAVE TWO POINTERS LEFT AND RIGHT
        """

        left = 0
        jumps = 0
        right = 0
        farthest = 0
        while right < len(nums)-1:
            for i in range(left, right+1):
                farthest = max(farthest, nums[i]+i)
            
            left = right + 1
            right = farthest
            jumps+=1
        return jumps
            
                
