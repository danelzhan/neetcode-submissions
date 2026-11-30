class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        memo = [[None for _ in range(len(text2))] for _ in range(len(text1))]

        return self.help(text1, text2, 0, 0, memo)

    def help(self, t1, t2, p1, p2, memo):

        if p1 >= len(memo) or p2 >= len(memo[p1]):
            return 0

        if memo[p1][p2] != None:
            return memo[p1][p2]

        if t1[p1] == t2[p2]:
            res = 1 + self.help(t1, t2, p1 + 1, p2 + 1, memo)
        else:
            res = max(self.help(t1, t2, p1 + 1, p2, memo),
                      self.help(t1, t2, p1, p2 + 1, memo))

        memo[p1][p2] = res
        
        return memo[p1][p2]

