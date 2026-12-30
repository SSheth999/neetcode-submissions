import math
from typing import List

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # going to track in two 
        # one arr that multiplies everything to left
        # one arr that multiplies everything to the right 

        l_mult = 1
        r_mult = 1
        l_arr = [0] * len(nums)
        r_arr = [0] * len(nums)

        for i in range(len(nums)):
            l_arr[i] = l_mult
            r_arr[-1-i] = r_mult

            l_mult *= nums[i]
            r_mult *= nums[-1-i]
        
        return [l*r for l,r in zip(l_arr, r_arr)]