import math
from typing import List

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        # 2 arrays tracking everything LEFT and RIGHT of index product
        l_arr = [0] * len(nums)
        r_arr = [0] * len(nums)
        # running product tracker 
        l_mult = 1
        r_mult = 1

        # iterate through index of arrays for left 
        for i in range(len(nums)):
            # have to go in reverse for right array
            r_index = -1-i
            # have to associate this w/ index of the arrs before 
            # this is why when for example left index is on the first element, it stays as 1 because there is nothing left to it so no need to multiply by itself bc it will mult by itself 
            l_arr[i] = l_mult
            r_arr[r_index] = r_mult 
            # running products
            l_mult *= nums[i]
            r_mult *= nums[r_index]

        # result will be an array that multiplies the corresponding indexes of the 2 arrays 
        # this will get the product LEFT times product RIGHT
        result = [l*r for l,r in zip(l_arr, r_arr)]
        return result 