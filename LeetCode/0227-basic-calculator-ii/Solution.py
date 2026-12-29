class Solution:
    def calculate(self, s: str) -> int:
        stack = []
        num = 0 
        op = "+"
        for i in range(len(s)):
            if s[i].isdigit():
                num = num * 10 + int(s[i])
            if s[i] in "+-*/" or i == len(s) - 1:
                if op == '+': stack.append(num)
                if op == "-": stack.append(-num)
                if op == '*': stack.append(stack.pop() *num)
                if op == "/": stack.append(int(stack.pop()/num))
                op = s[i]
                num = 0
        return sum(stack)