class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ctr = 0
        freqs = {}
        freqt = {}
        for char in s:
            if char not in freqs:
                freqs[char] = 0
            freqs[char] +=1
        for char in t:
            if char not in freqt:
                freqt[char] = 0
            freqt[char] +=1
        if freqs == freqt:
            return True
        return False

        


# dictionaries for both checking frequency
        