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

            if v not in cols[col]:
                cols[col].add(v)
            else:
                return False

            if v not in rows[row]:
                rows[row].add(v)
            else:
                return False
            
            if v not in boxes[tuple(box)]:
                boxes[tuple(box)].add(v)
            else:
                return False

        return True