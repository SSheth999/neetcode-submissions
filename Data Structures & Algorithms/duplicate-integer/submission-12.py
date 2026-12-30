class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        tracked = set()
        for n in nums:
            if n in tracked:
                return True
            tracked.add(n)
        return False