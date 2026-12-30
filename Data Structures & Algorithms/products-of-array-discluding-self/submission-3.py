import math
from typing import List

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # 2 arrays
        # one tracks product of everything LEFT of index
        # one tracks product of everything RIGHT of index 

        # multiply the 2 indexes together and create array like that matching them up 

        l_mult = 1
        r_mult = 1
        l_arr = [0] * len(nums)
        r_arr = [0] * len(nums)

        for i in range(len(nums)):
            # i will be for everything left 
            # j will be for everything right 
            j = -1 - i 
            
            # indexes will be the running product thus far on either left or right side
            l_arr[i] = l_mult 
            r_arr[j] = r_mult 

            # will continue running product 
            l_mult *= nums[i]
            r_mult *= nums[j]
        
        return [l*r for l,r in zip(l_arr, r_arr)]
