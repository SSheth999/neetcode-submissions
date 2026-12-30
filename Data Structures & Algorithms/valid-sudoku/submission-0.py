from collections import defaultdict
class Solution:
    def isValidSudoku(self, board):
        """
        :type board: List[List[str]]
        :rtype: bool
        """
        rows = defaultdict(set) # key: index of row
        cols = defaultdict(set) # key: index of col 
        boxes = defaultdict(set) # key: (row/3, col/3)
        
        # traverse through
        for r in range(9):
            for c in range(9):
                # continue if empty space 
                if board[r][c] == ".":
                    continue

                # check for duplicates in row
                if board[r][c] in rows[r]:
                    return False

                # check for duplicates in col 
                if board[r][c] in cols[c]:
                    return False
                
                # check for duplicates in box:
                if board[r][c] in boxes[(r//3, c//3)]:
                    return False
                
                # add to hashsets 
                rows[r].add(board[r][c])
                cols[c].add(board[r][c])
                boxes[(r//3, c//3)].add(board[r][c])
        
        # return True if no conditions failed 
        return True 
        