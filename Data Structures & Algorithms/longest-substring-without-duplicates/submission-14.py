class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
    
        seen = {}
        i = 0
        j = 0
        res = 0

        while j < len(s):
            if seen.get(s[j]) == None:
                seen[s[j]] = 1
            else:
                seen[s[j]] += 1
                while seen[s[j]] > 1:
                    seen[s[i]] -= 1
                    i += 1

            if j - i + 1 > res:
                res = j - i + 1
            j += 1

        return res
