class Solution:
    def rob(self, nums: List[int]) -> int:
        return self.help(nums, 0, {})
        
    def help(self, nums, i, memo):
        if i >= len(nums):
            return 0

        if memo.get(i) is not None:
            return memo[i]

        resCurrent = nums[i] + self.help(nums, i + 2, memo)
        resNext = self.help(nums, i + 1, memo)

        memo[i] = max(resCurrent, resNext)

        return memo[i]