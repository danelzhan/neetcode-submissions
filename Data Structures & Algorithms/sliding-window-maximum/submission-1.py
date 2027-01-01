class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        m = []

        for i in range(len(nums)):
            m.append((nums[i], i))



        m.sort()

        res = [None] * (len(nums) - k + 1)
        placed = 0

        while placed < len(res):
            n = m.pop()
            i = n[1]
            val = n[0]
            for j in range(max(0, i-k+1), min(i, len(nums)-k)+1):
                if res[j] is None:
                    res[j] = val
                    placed += 1

        return res
        

        

        