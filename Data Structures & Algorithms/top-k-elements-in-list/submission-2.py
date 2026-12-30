class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqtable = {}
        for n in nums:
            freqtable[n] = freqtable.get(n, 0) + 1
        
        result=sorted(freqtable.items(), key=lambda num: num[1], reverse=True)
        return [item[0] for item in result[:k]]