class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # edge case: if only 1 element j return it 
        # iterate through, keep a running sum and keep tracking. if sum ever becomes greater at some point at a certain element, reset and start at that element and continue from there 
        current_sum = nums[0]
        max_sum = nums[0]

        for n in nums[1:]:
            current_sum+=n
            current_sum = max(n, current_sum)
            max_sum = max(current_sum, max_sum)
        
        return max_sum

    