class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        return self.bsearch(matrix, 0, len(matrix) * len(matrix[0]), target)
        
    def bsearch(self, m, bot, top, t):
        mid = (bot + top) // 2
        if mid < 0 or mid >= len(m) * len(m[0]):
            return False
        if bot > top:
            return False
        c = self.translate(m, mid)
        print(c)
        val = m[c[0]][c[1]] 
        if val == t:
            return True
        elif val > t:
            return self.bsearch(m, bot, mid-1, t)
        else:
            return self.bsearch(m, mid+1, top, t)


    def translate(self, matrix, l) -> tuple[int, int]:
        i = l // len(matrix[0])
        j = l % len(matrix[0])

        return (i, j)