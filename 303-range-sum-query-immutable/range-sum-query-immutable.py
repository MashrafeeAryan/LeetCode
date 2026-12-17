class NumArray:
    """
    U:
        Input: array of nums with vairous numbers for init. for sum range, left and right numbers
        to decide range where left can be eqaul to right
        Output: Sum of all numbers between nums[left:right+1(inclusive)]

        Notes: 
        - we have to create a proper function
        - check if slicing is optimal

    P:
    1. initialize nums in init function
    2. in sumRange, we can use sum(slcing)
    3. We don't need to implmenet sliocing if loop does the work ecause it creaes a overhead and extra space
    4. If we have a curr_sum = 0
    5. loop through from range(left, right)
    6. we can do it

    It will fail:
    - if left or right do not exist 
    - if left or right go beyond the range
    - if not left <= right 
    
    """
    """
    What if?
    We do a loop in init where we add the running sum of a nums[i] in hash map
    with index as keys and running sum as values
    When we run sumRange(): we can do one operation
    subtract running sum of index left from sum of index right
    so we dont have to do 100  million interations
    """
    def __init__(self, nums: list[int]):
        self.nums = nums
        self.running_sum = {}

        total_sum = 0
        for index in range(len(self.nums)):
            total_sum +=nums[index]
            self.running_sum[index] = total_sum



    def sumRange(self, left: int, right: int) -> int:
        if left == 0:
            return self.running_sum[right]
        else:
            return self.running_sum[right] - self.running_sum[left-1]




# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)