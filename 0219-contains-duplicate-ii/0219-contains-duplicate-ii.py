class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        """
        nums - an arrya of ints
        k = an int
        we there are duplicates where i and j are different indices 
        abs(i-j) <=k
        Edge case:
        How many duplicates we can have

        First find which indices duplicates
        store all the indices as a list where that specifc valeu appears


        """

        # seen
        seen = defaultdict(int)
        # seen will have the values we have already seen and it's recent index

        for idx in range(len(nums)):
            if nums[idx] in seen:
                index = seen[nums[idx]] # we look for that recent index
                if abs(idx-index) <= k:
                    return True
            seen[nums[idx]] = idx
        return False