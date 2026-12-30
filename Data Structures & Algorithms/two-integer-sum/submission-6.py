class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        sols = []

        for idx, i in enumerate(nums): 
            diff = target-i
            if diff in hashmap:
                sols.append(hashmap[diff])
                sols.append(idx)
                return sols
            hashmap[i] = idx