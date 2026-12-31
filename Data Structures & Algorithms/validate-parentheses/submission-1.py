class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False
        bracket_stack = []
        for i in s:
            if not bracket_stack:
                bracket_stack.append(i)
                continue
            curr_b = bracket_stack[-1]
            if i == ')' and curr_b == '(':
                bracket_stack.pop()
            elif i == '}' and curr_b == '{':
                bracket_stack.pop()
            elif i == ']' and curr_b == '[':
                bracket_stack.pop()
            elif i == '(' or  i =='[' or i == '{':
                bracket_stack.append(i)
            else:
                return False
        if bracket_stack:
            return False
        return True

        