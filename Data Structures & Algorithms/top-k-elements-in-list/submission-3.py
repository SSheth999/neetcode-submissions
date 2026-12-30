class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # designate dict
        freqtable = {}

        # get freqs of each number
        for n in nums:
            freqtable[n] = freqtable.get(n, 0) + 1

        # sort the dict items by the frequency (value of the pair)
        result = sorted(freqtable.items(), key=lambda num: num[1], reverse=True)
        # splice the sorted dict to the kth index and return the keys (actual numbers)
        acc_result = [item[0] for item in result[:k]]
        return acc_result
