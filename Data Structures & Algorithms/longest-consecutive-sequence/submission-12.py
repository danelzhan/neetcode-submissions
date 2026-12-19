class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # then iterate through the list. for each num i
        # see if i + 1 is hashed. if it is, see if i + 1 + 1
        # is hashed. Each one that is hashed has been "used"
        # and then i will be marked with their length. this way,
        # we only iterate through each of the values at most twice
        # O(n)
        # dont even need to hash. also, need a dict for the lengths
        # nevermind we do need to hash for O(1) lookups
        lengths = [1] * len(nums) # holds the length of the sequence that is above it
        seen = {} # hashes nums[i] to i

        for i in range(len(nums)):
            if seen.get(nums[i]) is None:
                seen[nums[i]] = i
        
        for i in range(len(nums)):

            l = 1
            j = nums[i]
            while j + 1 in seen:
                if lengths[seen[j+1]] != 1:
                    l += lengths[seen[j+1]]
                    break
                seen.pop(j+1)
                l += 1
                j += 1
            lengths[i] = l

        maxLength = 0
        for i in lengths:
            if i > maxLength:
                maxLength = i
        return maxLength
            
        