class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        # right pointer decrease if sum > target 
        # left pointer increase if sum < target


        # 1, 2, 3, 4, 5, 6
 
        # since one indexed, will have to add to it 
        left, right = 0, len(numbers) - 1

        while left < right: 
            total = numbers[left]+numbers[right]
            if total == target:
                return [(left+1), (right+1)]
            if total > target:
                right -= 1
            if total < target:
                left += 1
        