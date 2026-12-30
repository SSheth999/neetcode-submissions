class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = []
        count = 1
        while count <= 2:  # Runs twice to duplicate elements
            for i in nums:
                ans.append(i)
            count += 1
        return ans

        
        
            
        
        