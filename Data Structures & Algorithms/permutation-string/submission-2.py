class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        seen = {}
        for c in s1:
            if seen.get(c) is None:
                seen[c] = 1
            else:
                seen[c] += 1

        i = 0
        j = 0
        sub = {}
        while j < len(s2) and i < len(s2):
            

            if sub == seen:
                return True

            sub[s2[j]] = sub[s2[j]] + 1 if sub.get(s2[j]) is not None else 1
            j += 1
            while (seen.get(s2[i]) is None or sub[s2[i]] > seen[s2[i]]) and i < j-1:
                if sub[s2[i]] > 1:
                    sub[s2[i]] -= 1
                else:
                    del sub[s2[i]]
                i += 1

        return seen == sub

            
                