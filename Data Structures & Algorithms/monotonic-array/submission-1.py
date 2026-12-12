class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        new = sorted(nums)
        return new == nums or new == nums[::-1]