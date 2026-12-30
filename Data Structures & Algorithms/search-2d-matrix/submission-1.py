class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for row in matrix:
            lo = 0
            hi = len(row)-1
            while lo <= hi:
                mid = lo + (hi-lo)//2
                if row[mid] < target:
                    lo = mid+1
                elif row[mid] > target:
                    hi = mid - 1
                else:
                    return True     
        return False

        

        