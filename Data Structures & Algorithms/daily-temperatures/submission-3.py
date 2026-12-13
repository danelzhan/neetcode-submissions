class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = [(temperatures[-1], len(temperatures)-1)]
        res = [0] * len(temperatures)

        for i in range(len(temperatures)-1, 0, -1):
            t = temperatures[i]
            if t > temperatures[i-1]:
                stack.append((t, i))
                res[i-1] = 1
            else:
                while stack and temperatures[i-1] >= stack[-1][0]:
                    stack.pop()
                if stack:
                    res[i-1] = stack[-1][1] - i + 1
                else:
                    res[i-1] = 0

            

        return res
