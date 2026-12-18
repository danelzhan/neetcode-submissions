class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operands = []
        res = int(tokens[0])
        for i in range(len(tokens)):
            c = tokens[i]
            if c == "+" or c == "-" or c == "*" or c == "/":
                operand = operands.pop()
                res = operands.pop()
                if c == "+":
                    res += operand
                elif c == "-":
                    res -= operand
                elif c == "*":
                    res = res * operand
                elif c == "/":
                    res = int(res / operand)
                operands.append(res)
            else:
                operands.append(int(c))
        return res if res is not None else operand