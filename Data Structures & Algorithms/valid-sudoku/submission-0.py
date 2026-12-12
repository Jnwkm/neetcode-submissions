from collections import Counter

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # 1. Check all rows and columns
        for i in range(9):
            row = board[i]
            col = [board[r][i] for r in range(9)] # Cleaner than map/lambda
            
            if not self.isValid(row) or not self.isValid(col):
                return False

        # 2. Check all 3x3 boxes (jump by 3: 0, 3, 6)
        for box_row in range(0, 9, 3):
            for box_col in range(0, 9, 3):
                box = []
                for r in range(box_row, box_row + 3):
                    for c in range(box_col, box_col + 3):
                        box.append(board[r][c])
                
                if not self.isValid(box):
                    return False

        return True

    def isValid(self, section: List[str]) -> bool:
        counts = Counter(section)
        for k in counts:
            if k != '.' and counts[k] > 1:
                return False
        return True
