class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            length = str(len(s))
            while len(length) < 3:
                length = "0" + length
            res += length
            res += s

        return res

    def decode(self, s: str) -> List[str]:
        print(s)
        if len(s) == 0:
            return []

        l = 0
        res = []
        i = 0
        
        while i < len(s):
            l = int(s[i:i+3])
            j = 1
            res.append(s[i+3:i+3+l])
            i = i+3+l

        return res