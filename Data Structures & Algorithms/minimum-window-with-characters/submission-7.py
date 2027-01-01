class Solution:
    def minWindow(self, s: str, t: str) -> str:
        seen = {}
        need = {}

        for c in t:
            if need.get(c) == None:
                need[c] = 1
            else:
                need[c] += 1


        i = 0
        j = 0
        iRes = 0
        jRes = len(s) + 1

        seen[s[j]] = 1


        needsCheck = True
        valid = False

        while True:

            if ((not needsCheck or valid or self.check(seen, need)) and i <= j):
                if not valid and needsCheck:
                    valid = True
                if j - i < jRes - iRes:
                    iRes = i
                    jRes = j
                seen[s[i]] -= 1
                needsCheck = need.get(s[i]) is not None
                if need.get(s[i]) is not None and seen[s[i]] < need[s[i]]:
                    valid = False
                if seen[s[i]] <= 0:
                    seen.pop(s[i])
                i += 1
            elif i <= j and j == len(s)-1:
                seen[s[i]] -= 1
                needsCheck = True if need.get(s[i]) is not None else needsCheck
                if need.get(s[i]) is not None and seen[s[i]] < need[s[i]]:
                    valid = False
                if seen[s[i]] <= 0:
                    seen.pop(s[i])
                i += 1
            else:
                j += 1
                if j >= len(s):
                    break
                if seen.get(s[j]) != None:
                    seen[s[j]] += 1
                else:
                    seen[s[j]] = 1

        if jRes == len(s) + 1:
            return ""

        return s[iRes:jRes+1]

    def check(self, seen, need):
        for key, value in need.items():
            if seen.get(key) == None or seen[key] < value:
                return False

        return True
