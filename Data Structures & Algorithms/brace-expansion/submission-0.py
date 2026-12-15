class Solution:
    def expand(self, s: str) -> List[str]:
        # {a,b} c {d,e} f
        # start backwards at len(s)
        # for each permutation, add to a set
        # add to set as iterating
        # easier to do this recursivley
        return self.help(s, 0, {})

    def help(self, s, i, memo) -> List[str]:

        print(i)

        if memo.get(i) is not None:
            return memo[i]

        if i >= len(s):
            return [""]

        if s[i] != '{':
            print("normal")
            res = [s[i] + curr for curr in self.help(s, i+1, memo)]
            memo[i] = res
            return res

        end = i
        for j in range(i, len(s)):
            if s[j] == '}':
                end = j
                break
        
        options = self.parse(s[i:end+1])
        print("add")

        res = self.help(s, end+1, memo)
        appendedRes = []
        for c in options:
            appendedRes += [c + curr for curr in res]
        
        memo[i] = appendedRes
        return appendedRes


        
    def parse(self, s) -> str:
        res = s[1:len(s) - 1].split(',')
        return res
        
        
        