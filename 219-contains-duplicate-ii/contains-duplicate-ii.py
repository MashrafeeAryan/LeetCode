class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        """
        1. seen = key: element, the index as value
        2.loop throuhg nums
        3. 
        """

        seen = defaultdict(int)
        for idx, num in enumerate(nums):
            if num in seen:
                j = seen[num]
                if abs(idx-j) <=k:
                    return True
                seen[num] = idx
            seen[num] = idx
        return False