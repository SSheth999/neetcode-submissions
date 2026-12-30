class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freqmap_s = {}
        freqmap_t = {}

        for char in s:
            freqmap_s[char] = freqmap_s.get(char, 0) + 1
        
        for char in t:
            freqmap_t[char] = freqmap_t.get(char, 0) + 1
        
        if freqmap_s == freqmap_t:
            return True
        
        return False 