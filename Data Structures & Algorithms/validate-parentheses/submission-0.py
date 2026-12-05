class Solution:
    def isValid(self, s: str) -> bool:
        
        stack = []

        for b in s:

            if b == '[' or b == '{' or b == '(':
                stack.append(b)
            elif stack:
                o = stack.pop()
                if (o == '[' and b == ']') or (o == '(' and b == ')') or (o == '{' and b == '}'):
                    continue
                else:
                    return False
            else:
                return False
        
        if not stack:
            return True

        return False