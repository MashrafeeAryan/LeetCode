class NumArray:

    """
    We are given an interger array nums
    we want to get the sum of the array wiuthing the range of left and right inclusive.
    Running sum 
    where for every index as keys we add the sum till that index in the dictionary. so the index will be they key and the sum till that index will be the value

    when we get right and left
    sums_dict[right] - sums_dict[left]
    """
    def __init__(self, nums: list[int]):
        self.nums = nums
        self.sums_dict = defaultdict(int)
        curr_sum = 0
        for idx, num in enumerate(nums):
            curr_sum+=num
            self.sums_dict[idx] = curr_sum


    def sumRange(self, left: int, right: int) -> int:
        if left !=0:
            return self.sums_dict[right] - self.sums_dict[left-1]
        else:
            return self.sums_dict[right]

# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)