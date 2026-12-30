class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        freqtable = {}
        majority = len(nums)/2

        for n in nums:
            freqtable[n] = freqtable.get(n, 0) + 1
            if freqtable[n] > majority:
                return n
