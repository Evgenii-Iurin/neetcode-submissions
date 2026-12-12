from collections import defaultdict

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        cols = defaultdict(set)
        rows = defaultdict(set)
        boxes = defaultdict(set)

        for i in range(81): # 0 .. 80
            col = i % 9 # 12 % 9 --> 3
            row = i // 9 # 12 // 9 --> 1
            box = (row // 3, col // 3)            

            v = board[row][col]

            if v == '.':
                continue

            if v in cols[col] or v in rows[row] or v in boxes[box]:
                return False

            cols[col].add(v)
            rows[row].add(v)
            boxes[box].add(v)

        return True