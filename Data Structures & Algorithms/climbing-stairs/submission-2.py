class Solution:
    def climbStairs(self, n: int) -> int:
        memo = {}
        memo[0] = 1

        return self.helper(n, memo)
   
    def helper(self, n, memo):
        if n < 0:
            return 0
        if memo.get(n) != None:
            return memo[n]

        res = self.helper(n-1, memo) + self.helper(n-2, memo)
        memo[n] = res

        return res
        

        
 