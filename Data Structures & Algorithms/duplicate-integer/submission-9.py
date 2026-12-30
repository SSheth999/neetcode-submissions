class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        freqmap = {}
        for n in nums:
            freqmap[n] = freqmap.get(n, 0) + 1 
            if freqmap[n] > 1:
                return True
        
        return False
