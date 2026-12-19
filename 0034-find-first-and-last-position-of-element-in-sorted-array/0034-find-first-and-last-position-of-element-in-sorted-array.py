class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        """
        U: Input a kist of ascending order integers
        the target
        our output index of range
        [left, right]
        What if the target is not inside nums?
        Return [-1,-1]
        We can do a simple binary search 

        """

        # one binary search and see if we can get target
        # if mid == target, 
        # right = mid we are moving the right side
        # we will do another bianry search to find the right boiundary
        #if mid == target: left = mid
        # for the first binary search. if we never find target
        # return [-1,-1]
        if len(nums)==0:
            return [-1,-1]
        left, right = 0, len(nums)-1
        result = []
        # first boundary
        while left < right:
            mid = (left+right)//2

            if nums[mid] == target:
                right = mid
            
            elif nums[mid]< target:
                left = mid + 1
            else:
                right = mid
        
        if nums[left] == target:
            result.append(left)
        else:
            return [-1,-1]
        
        #secondary binary search to find the farthest msot index that matches the target
        left, right = 0, len(nums)-1

        while left < right:
            mid = math.ceil((left+right)/2)

            if nums[mid]== target:
                left = mid
            elif nums[mid] < target:
                left = mid
            else:
                right = mid - 1

        if nums[right] == target:
            result.append(right)
        else:
            return [-1,-1]
        
        return result