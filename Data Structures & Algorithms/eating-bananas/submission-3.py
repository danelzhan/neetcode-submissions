class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # if h == len(piles), then its just max(piles)
        # if piles[i] <= k, then time[i] = 1
        # if piles[i] > k, then time[i] = ceil(piles[i] / k)
        # k min = 1, k max = max(piles)

        return self.binSearch(piles, 1, max(piles), h, max(piles))

    def binSearch(self, piles, bot, top, h, res):
        k = (bot + top) // 2

        if top < bot:
            return res

        if self.validateK(piles, k, h):
            if k < res:
                res = k
            return self.binSearch(piles, bot, k - 1, h, res)
        else:
            return self.binSearch(piles, k + 1, top, h, res)



        

    def validateK(self, piles, k, h):
        count = 0
        for i in piles:
            if i <= k:
                count += 1
            else:
                count += math.ceil(i / k)

        return count <= h
