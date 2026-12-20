class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        """
        U: we have to return true only if there are duplicates
        otherwise false
        len(set(nums)) == len(nums)

        """
        return not len(set(nums)) == len(nums)