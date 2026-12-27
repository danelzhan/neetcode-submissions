class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        seen2 = []

        for i in range(len(nums)):
            seen = {}
            target = 0 - nums[i]
            for j in range(i+1, len(nums)):
                if target - nums[j] in seen and self.isSeen(set([nums[i], target-nums[j], nums[j]]), seen2):
                    res.append([nums[i], target-nums[j], nums[j]])
                    seen2.append(set([nums[i], target-nums[j], nums[j]]))
                    
                seen[nums[j]] = j

        
        return res

    def isSeen(self, s, seen2):
        for seen in seen2:
            if s == seen:
                return False
        return True
