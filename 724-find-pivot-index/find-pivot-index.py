class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        """
        What if we have two arrays. One has sum of all left elements except itself.
        Right array ha sum of all right elements except itself.
        So the pviot if nums[i] is a pivot point. rightarrya[i] == leftarrya[i]

        """
        total = sum(nums)
        left_sum = 0

        for i in range(len(nums)):
            # The sum of the right side 
            right_sum = total - left_sum - nums[i]
            if left_sum == right_sum:
                return i
            left_sum += nums[i]
        return -1