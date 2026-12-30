class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        current_sum = 0
        max_sum = float('-inf') 
        for n in nums:
            current_sum += n
            # maximum of the current num and the current sum will overtake the current sum 
            current_sum = max(n, current_sum)
            max_sum = max(max_sum, current_sum)
        return max_sum