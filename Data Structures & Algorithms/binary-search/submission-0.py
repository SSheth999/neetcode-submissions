class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        
        lo = 0
        hi = n - 1

        while lo <= hi:
            mid = lo + (hi - lo) //2
            if nums[mid] == target:
                return mid
            if target < nums[mid]:
                hi = mid - 1
            if target > nums[mid]:
                lo = mid + 1
        return -1
        