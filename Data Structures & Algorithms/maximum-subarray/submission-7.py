class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # edge case: if only 1 element j return it 
        # iterate through, keep a running sum and keep tracking. if sum ever becomes greater at some point at a certain element, reset and start at that element and continue from there 
        current_sum = nums[0]
        max_sum = nums[0]

        for i in range(1,len(nums)):
            current_sum += nums[i]
            # if the number is > than current_sum it becomes it
            current_sum = max(nums[i], current_sum)
            max_sum = max(current_sum, max_sum)

        return max_sum
    