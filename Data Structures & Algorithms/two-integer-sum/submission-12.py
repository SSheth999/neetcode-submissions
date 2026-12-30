class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # key is num value is index
        seen = {}

        for idx, n in enumerate(nums):
            result = target - n
            if result in seen:
                return [seen[result], idx]
            else:
                seen[n] = idx
        
        return None
        