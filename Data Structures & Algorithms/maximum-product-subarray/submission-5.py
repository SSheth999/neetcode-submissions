class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # keep running product 
        # current product become

        cur_max = nums[0]
        cur_min = nums[0]
        max_product = nums[0]

        for n in nums[1:]:
            temp_max = max(cur_max*n, cur_min*n, n)
            cur_min = min(cur_max*n, cur_min*n, n)
            cur_max=temp_max
            
            max_product = max(cur_max, max_product)
        return max_product