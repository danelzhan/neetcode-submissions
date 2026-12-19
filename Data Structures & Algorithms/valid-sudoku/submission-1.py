class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = {}
        cols = {}
        squares = {}

        for i in range(len(board)):
            for j in range(len(board[i])):
                val = board[i][j]
                if val == ".":
                    continue
                sqIndex = (i // 3) * 3 + (j // 3)
                if rows.get(i) is None:
                    rows[i] = set()
                if cols.get(j) is None:
                    cols[j] = set()
                if squares.get(sqIndex) is None:
                    squares[sqIndex] = set()
                if val in rows[i] or val in cols[j] or val in squares[sqIndex]:
                    return False

                rows[i].add(val)
                cols[j].add(val)
                squares[sqIndex].add(val)

        return True