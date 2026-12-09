class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        currSum = 0
        maxSum = -99999999

        for i in nums:

            if currSum < 0:
                currSum = i
            else:
                currSum += i

            if currSum > maxSum:
                maxSum = currSum 

        return maxSum
        



 