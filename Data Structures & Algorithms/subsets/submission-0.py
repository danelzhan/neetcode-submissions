class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        if len(nums) is 0:
            return [[]]

        prevSets = self.subsets(nums[1:len(nums)])
        newSets = []
        for s in prevSets:
            newS = s.copy()
            newS.append(nums[0])
            newSets.append(newS)

        return newSets + prevSets