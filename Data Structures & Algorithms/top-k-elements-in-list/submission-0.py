class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}
        for n in nums:
            hashmap[n] = hashmap.get(n, 0) + 1
                
        sorted_hashmap = sorted(hashmap.items(), key=lambda item: item[1], reverse=True)

        act_numbers = [key for key,value in sorted_hashmap]
        
        return (act_numbers[:k])
