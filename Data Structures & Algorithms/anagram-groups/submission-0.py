from collections import defaultdict
from typing import List

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # 1. Create a master dictionary to hold groups
        # defaultdict automatically creates an empty list [] for new keys
        anagram_map = defaultdict(list)
        
        for s in strs:
            # 2. Sort the string to create a universal key
            # sorted("eat") -> ['a', 'e', 't'] -> "".join() -> "aet"
            sorted_key = "".join(sorted(s))
            
            # 3. Add the original word to its matching sorted key list
            anagram_map[sorted_key].append(s)
            
        # 4. Return just the grouped lists
        return list(anagram_map.values())
