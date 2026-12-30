class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        for x in range(len(nums)):
            if nums[x] in nums[x+1:]:
                return True
        return False

