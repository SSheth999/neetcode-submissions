class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for row in matrix:
            for c in row:
                if c == target:
                    return True
        return False

        

        