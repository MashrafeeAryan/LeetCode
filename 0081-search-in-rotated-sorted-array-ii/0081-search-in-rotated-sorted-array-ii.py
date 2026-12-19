class Solution:
    def search(self, nums: list[int], target: int) -> bool:
        """
        U: we ar etrying find target in nums
        our input is numms and targe
        Since it's increasng order a binary search would be great option ir saves complexity from a linear search
        binary search - Ologn

        """
        if target in nums:
            return True
        else:
            return False