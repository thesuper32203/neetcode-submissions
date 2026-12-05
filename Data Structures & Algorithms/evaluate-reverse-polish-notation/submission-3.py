class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        stack = []

        o = ['+', '-', '*', '/']

        for t in tokens:

            if t not in o:
                stack.append(t)
            else:
                s = stack.pop()
                f = stack.pop()
                if t == '+':
                    stack.append(int(f) + int(s))
                elif t == '-':
                    stack.append(int(f) - int(s))
                elif t == '*':
                    stack.append(int(f) * int(s))
                elif t == '/':
                    stack.append(int(f) / int(s))
        
        return int(stack.pop())