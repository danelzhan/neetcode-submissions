class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if (len(nums) == 1):
            if nums[0] == target:
                return 0
            return -1

        return self.helper(nums, target, len(nums), 0)
        

    def helper(self, nums, target, top, bot):
        mid = (top + bot) // 2

        if (top < bot or mid >= len(nums) or mid < 0):
            return -1
        if nums[mid] == target:
            return mid


        
        if target > nums[mid]:
            return self.helper(nums, target, top, mid + 1)
        else:
            return self.helper(nums, target, mid - 1, bot)