class Solution:
    def findMin(self, nums: list[int]) -> int:
        """
        U:minimum is the pivot point we just need to find the pivot point

        

        """
        left, right = 0, len(nums)-1
        while left < right:
            mid  = (left+right)//2

            if nums[mid] < nums[right]:
                right = mid
            else:
                left = mid + 1
            
        return nums[left]