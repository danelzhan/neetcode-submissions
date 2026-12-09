class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        maxChar = s[0]
        maxCount = 0
        seen = {}
        replacements = 0
        i = 0
        j = 0
        res = 0
       

        while j < len(s):

            if replacements > k and i < j:
                print("-" ,s[i])
                if s[i] == maxChar and seen[maxChar] <= (j - i + 1) // 2:
                    seen[s[i]] -= 1
                    i += 1
                    maxChar = self.findLargest(seen)
                    maxCount = seen[maxChar]
                    replacements = j - i + 1- maxCount
                    print("new", replacements)
                    # 0 0 1 1 3 3 3
                elif s[i] == maxChar:
                    seen[s[i]] -= 1
                    i += 1
                else:
                    seen[s[i]] -= 1
                    i += 1
                    replacements -= 1

                if replacements <= k:
                    j += 1

            else:
                c = s[j]
                print(c)
                print("max", maxChar)
                if seen.get(c) != None:
                    seen[c] += 1
                else:
                    seen[c] = 1

                if seen[c] > seen[maxChar]:
                    maxChar = c
                    maxCount = seen[maxChar]
                    replacements = j - i + 1 - maxCount
                    print("new", replacements)

                if c != maxChar:
                    replacements += 1
                    print(replacements)
                    if replacements > k:
                        continue


                if j - i + 1 > res:
                    res = j - i + 1
                j += 1
            
        return res


    def findLargest(self, seen):
        maxValue = -1
        maxKey = -1
        for key, value in seen.items():
            if value > maxValue:
                maxValue = value
                maxKey = key

        return maxKey
                
