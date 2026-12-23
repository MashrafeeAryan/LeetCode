class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        """
        I: array of nums
        positive? - all
        increasing 
        can be empty array
        edge case: if only one target

        1. regular binary search, l = 0, right = len(nnums)-1
        2. 
        """
        start = -1
        end = -1
        left, right = 0, len(nums)-1
        while left<=right:
            mid = (left+right)//2

            if nums[mid] > target:
                right = mid -1
            elif nums[mid] < target:
                left = mid + 1
            else:
                start = mid
                right = mid -1
    
        left, right = 0, len(nums)-1
        while left<=right:
                mid = (left+right)//2

                if nums[mid] > target:
                    right = mid -1
                elif nums[mid] < target:
                    left = mid + 1
                else:
                    end = mid
                    left = mid + 1

        return [start,end]