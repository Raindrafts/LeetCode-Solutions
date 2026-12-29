class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []
        for t in tokens:
            if t == "+":
                b,a = stack.pop(), stack.pop()
                stack.append(a+b)
            elif t =="-":
                b,a = stack.pop(),stack.pop()
                stack.append(a-b)
            elif t == "*":
                b,a=stack.pop(),stack.pop()
                stack.append(a*b)
            elif t == "/":
                b,a=stack.pop(),stack.pop()
                stack.append(int(a/b))
            else: stack.append(int(t))
        return sum(stack)