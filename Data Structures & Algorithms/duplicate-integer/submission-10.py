class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        tracker= []
        for n in nums:
            if n not in tracker:
                tracker.append(n)
            else:
                return True
        return False
