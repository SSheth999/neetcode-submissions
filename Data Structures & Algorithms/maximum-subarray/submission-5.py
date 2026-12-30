class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # edge case: if only 1 element j return it 
        if len(nums) == 1:
            return nums[0]


        # iterate through, keep a running sum and keep tracking. if sum ever becomes greater at some point at a certain element, reset and start at that element and continue from there 
        current_sum = 0
        max_sum = nums[0]
        
        for num in nums:
            current_sum += num 
            if num > current_sum:
                current_sum = num
            current_sum = max(num, current_sum)

            max_sum = max(current_sum, max_sum)

        return max_sum
        
